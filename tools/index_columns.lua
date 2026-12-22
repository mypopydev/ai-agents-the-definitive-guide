-- 索引部分按原书印刷惯例排成双栏，其余部分保持单列。
-- 在「索引」章标题之后插入 \begin{multicols}{2}，在「作者简介」章标题之前
-- \end{multicols}；PDF 链需加载 multicol 宏包（见 pdf_header.tex）。
-- 索引词条内容（原有英文与当前中文）不做任何改动。
-- 用法：pandoc --lua-filter=tools/index_columns.lua（仅挂 PDF 链）

local opened = false

function Blocks(blocks)
  local out = pandoc.List()
  for _, b in ipairs(blocks) do
    local handled = false
    if b.t == 'Header' then
      local title = pandoc.utils.stringify(b.content)
      if title == '索引' and not opened then
        out:insert(b)
        out:insert(pandoc.RawBlock('latex', '\\begin{multicols}{2}'))
        opened = true
        handled = true
      elseif title == '作者简介' and opened then
        out:insert(pandoc.RawBlock('latex', '\\end{multicols}'))
        out:insert(b)
        opened = false
        handled = true
      end
    end
    if not handled then out:insert(b) end
  end
  return out
end
