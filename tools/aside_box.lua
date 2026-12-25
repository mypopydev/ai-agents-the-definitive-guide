-- 把原书 <aside data-type="warning|tip|note"> 转换出的连续 BlockQuote 组
-- 合并为 mdframed 框：原先每个 `> ` 各生成一个 quote 环境、上下带 \topsep，
-- 标签/小标题/正文三段被拆散且与下文拉开距离。
-- 以标签块为界切分：连续的多个 aside（如前言排版约定的 tip/note/warning）应
-- 各成独立框，与原书每个 div[data-type] 各自带 border 一致。
-- 仅挂 PDF 链；内部块原样交给 pandoc 渲染，锚点 RawInline 交由 anchors.lua 处理。
-- 用法：pandoc --lua-filter=tools/aside_box.lua（仅对 LaTeX 输出生效）

local LABELS = {
  ['警告'] = true, ['提示'] = true, ['注'] = true,
  ['注意'] = true, ['重要'] = true, ['小心'] = true,
}

local function is_label(bq)
  for _, b in ipairs(bq.content) do
    if b.t == 'Para' then
      for _, el in ipairs(b.content) do
        if el.t == 'Strong' and LABELS[pandoc.utils.stringify(el.content)] then
          return true
        end
      end
      return false
    end
  end
  return false
end

-- 原书 div.tip / div[data-type="tip"] 等 aside 整体 font-size:90%，
-- 用 \small（10pt ≈ 91%）还原；字号局限在 mdframed 环境内，不影响正文。
local OPEN = '\\begin{mdframed}[linewidth=0.6pt,linecolor=black,'
  .. 'innertopmargin=6pt,innerbottommargin=6pt,'
  .. 'innerleftmargin=8pt,innerrightmargin=8pt]\n\\small'
local CLOSE = '\\end{mdframed}'

function Blocks(blocks)
  local out = pandoc.List()
  local i = 1
  while i <= #blocks do
    local b = blocks[i]
    if b.t == 'BlockQuote' and is_label(b) then
      out:insert(pandoc.RawBlock('latex', OPEN))
      local j = i
      while j <= #blocks and blocks[j].t == 'BlockQuote' do
        if j > i and is_label(blocks[j]) then
          out:insert(pandoc.RawBlock('latex', CLOSE))
          out:insert(pandoc.RawBlock('latex', '\\vspace{8pt}'))
          out:insert(pandoc.RawBlock('latex', OPEN))
        end
        for _, inner in ipairs(blocks[j].content) do
          if inner.t == 'Header' then
            -- 框内小标题不应带 \subsection 间距，也不该进目录/书签。
            out:insert(pandoc.Para({pandoc.Strong(inner.content)}))
          else
            out:insert(inner)
          end
        end
        j = j + 1
      end
      out:insert(pandoc.RawBlock('latex', CLOSE))
      i = j
    else
      out:insert(b)
      i = i + 1
    end
  end
  return out
end
