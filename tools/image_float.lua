-- 把「独立图片段 + 紧随的 blockquote 图注」合成为可浮动 figure。
-- 思路沿用参考译本 tools/image_float.lua：图注随 figure 走，避免图漂走后图注留在正文流。
-- 用法：pandoc --lua-filter=tools/image_float.lua（仅对 LaTeX 输出生效）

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

local function quote_text(bq)
  local parts = {}
  for _, blk in ipairs(bq.content) do
    if blk.t == 'Para' or blk.t == 'Plain' then
      parts[#parts + 1] = inlines_to_latex(blk.content)
    end
  end
  return table.concat(parts, '\\par ')
end

function Blocks(blocks)
  local out = pandoc.List()
  local i = 1
  while i <= #blocks do
    local b = blocks[i]
    local img = nil
    if b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Image' then
      img = b.content[1]
    end
    if img then
      local cap, j = '', i + 1
      local nxt = blocks[j]
      if nxt and nxt.t == 'BlockQuote' then
        cap = quote_text(nxt)
        j = j + 1
      end
      local tex = '\\begin{figure}[htbp]\n\\centering\n'
        .. '\\pandocbounded{\\includegraphics[keepaspectratio]{' .. img.src .. '}}\n'
      if cap ~= '' then
        tex = tex .. '\\caption*{' .. cap .. '}\n'
      end
      tex = tex .. '\\end{figure}'
      out:insert(pandoc.RawBlock('latex', tex))
      i = j
    else
      out:insert(b)
      i = i + 1
    end
  end
  return out
end
