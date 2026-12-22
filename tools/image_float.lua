-- 把「图片 + 图注」合成为可浮动 figure。
-- 思路沿用参考译本 tools/image_float.lua：图注随 figure 走，避免图漂走后图注留在正文流。
-- Pandoc 3.15 下图片行与 `> **图 N-M …**` 图注行之间无空行，AST 合并为单个
-- Para [锚点, Image, SoftBreak, '>', Strong]，`BlockQuote` 配对条件永不成立；
-- 故同时支持这种合并形态，并保留原有「Para[Image] + BlockQuote」形态。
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

local function is_space(el)
  return el.t == 'Space' or el.t == 'SoftBreak' or el.t == 'LineBreak'
end

-- 识别合并形态的 Para：前导锚点 + 单个 Image + `>` 图注文字。
-- 只有原文图注行的引用标记 '>' 仍在（lazy blockquote 被并入段落）才算图注，
-- 以免误伤正文里普通含图段落。返回 (前导 inlines, Image, 图注 inlines)。
local function image_caption(b)
  if b.t ~= 'Para' and b.t ~= 'Plain' then return nil end
  local cs, img, k = b.content, nil, nil
  for i, el in ipairs(cs) do
    if el.t == 'Image' then
      if img then return nil end
      img, k = el, i
    end
  end
  if not img then return nil end
  local rest = pandoc.List()
  for i = k + 1, #cs do rest:insert(cs[i]) end
  while #rest > 0 and is_space(rest[1]) do rest:remove(1) end
  if #rest == 0 or rest[1].t ~= 'Str' or rest[1].text ~= '>' then return nil end
  rest:remove(1)
  while #rest > 0 and is_space(rest[1]) do rest:remove(1) end
  if #rest == 0 then return nil end
  local pre = pandoc.List()
  for i = 1, k - 1 do
    if not is_space(cs[i]) then pre:insert(cs[i]) end
  end
  return pre, img, rest
end

function Blocks(blocks)
  local out = pandoc.List()
  local i = 1
  while i <= #blocks do
    local b = blocks[i]
    local img, cap, j = nil, '', i + 1
    if b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Image' then
      -- 原形态：独立图片段 + 紧随的 BlockQuote 图注
      img = b.content[1]
      local nxt = blocks[j]
      if nxt and nxt.t == 'BlockQuote' then
        cap = quote_text(nxt)
        j = j + 1
      end
    else
      -- 合并形态：单个 Para 内的 Image + SoftBreak + 图注文字
      local pre, im, cap_inlines = image_caption(b)
      if im then
        img, cap = im, inlines_to_latex(cap_inlines)
        -- 图片前的锚点 RawInline 必须保留，否则 \label 会丢失
        if #pre > 0 then out:insert(pandoc.Plain(pre)) end
      end
    end
    if img then
      local tex = '\\begin{figure}[htbp]\n\\centering\n'
        .. '\\pandocbounded{\\includegraphics[width=0.8\\linewidth,keepaspectratio]{' .. img.src .. '}}\n'
      if cap ~= '' then
        -- 图注原为整行 \textbf{}；改为更小字号楷体（\kaiti 见 pdf_header.tex）。
        local cap_text = cap:gsub('^\\textbf%{(.*)%}$', '%1')
        tex = tex .. '\\caption*{\\small\\kaiti ' .. cap_text .. '}\n'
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
