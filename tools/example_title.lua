-- 把示例/表题签段落（Markdown `**示例 N-M …**` / `**表 N-M …**`）在 LaTeX
-- 输出中改为 \small 加粗，避免与正文 11pt 同字号显得过大。
-- 原书这类是 <h5><span class="label">Example 1-6. </span>…</h5> 的题签。
-- 仅挂在 PDF 构建链；前导 <a id> 锚点 RawInline 必须保留，否则 \label 丢失。
-- 用法：pandoc --lua-filter=tools/example_title.lua（仅对 LaTeX 输出生效）

local function escape(s)
  s = s:gsub('\\', '\001')
  s = s:gsub('([{}%%#$&_])', '\\%1')
  s = s:gsub('\001', '\\textbackslash{}')
  return s
end

local function inlines_to_latex(inlines)
  local out = {}
  for _, el in ipairs(inlines) do
    local t = el.t
    if t == 'Str' then
      out[#out + 1] = escape(el.text)
    elseif t == 'Space' or t == 'SoftBreak' or t == 'LineBreak' then
      out[#out + 1] = ' '
    elseif t == 'Strong' then
      out[#out + 1] = '\\textbf{' .. inlines_to_latex(el.content) .. '}'
    elseif t == 'Emph' then
      out[#out + 1] = '\\emph{' .. inlines_to_latex(el.content) .. '}'
    elseif t == 'Code' then
      out[#out + 1] = '\\texttt{' .. escape(el.text) .. '}'
    elseif el.content then
      out[#out + 1] = inlines_to_latex(el.content)
    else
      out[#out + 1] = escape(pandoc.utils.stringify(el))
    end
  end
  return table.concat(out)
end

function Blocks(blocks)
  local out = pandoc.List()
  for _, b in ipairs(blocks) do
    local handled = false
    if b.t == 'Para' then
      local idx = nil
      for i, el in ipairs(b.content) do
        if el.t == 'Strong' then
          idx = i
          break
        end
        if el.t ~= 'RawInline' and el.t ~= 'Space' and el.t ~= 'SoftBreak' then
          break
        end
      end
      if idx then
        local label = pandoc.utils.stringify(b.content[idx].content)
        local is_example = label:match('^示例%s*%d+%-%d+') ~= nil
        local is_table = label:match('^表%s*%d+%-%d+') ~= nil
        if is_example or is_table then
          local pre = pandoc.List()
          for i = 1, idx - 1 do
            if b.content[i].t == 'RawInline' then pre:insert(b.content[i]) end
          end
          if #pre > 0 then out:insert(pandoc.Plain(pre)) end
          local inner = inlines_to_latex(b.content[idx].content)
          local rest = pandoc.List()
          for i = idx + 1, #b.content do rest:insert(b.content[i]) end
          if #rest > 0 then inner = inner .. inlines_to_latex(rest) end
          if is_table then
            -- 原书表题左对齐；中文版用更小字号楷体区别于正文。
            out:insert(pandoc.RawBlock('latex',
              '\\noindent{\\small\\kaiti ' .. inner .. '}\\par'))
          else
            out:insert(pandoc.RawBlock('latex',
              '\\noindent{\\small \\textbf{' .. inner .. '}}\\par'))
          end
          handled = true
        end
      end
    end
    if not handled then out:insert(b) end
  end
  return out
end
