-- 长表格进入页面时若剩余空间不足，longtable 可能把剩余行排到纸面之外
-- （组 3 G3-01：p264 表 12-4 后 3 行数据 top 达 838–962pt > 纸高 841.89pt）。
-- 在表格前插入 \needspace，让空间不足的表整体移到下一页并重复表头；
-- 空间充足的 61 张表分页不变。needspace 宏包见 pdf_header.tex。
-- 用法：pandoc --lua-filter=tools/table_needspace.lua（仅挂 PDF 链）

function Blocks(blocks)
  local out = pandoc.List()
  for _, b in ipairs(blocks) do
    if b.t == 'RawBlock' and b.format == 'latex'
        and b.text:match('^\\noindent%{\\small\\kaiti') then
      -- 表题由 example_title.lua 生成；needspace 放在表题前，保证题与表体一起换页，
      -- 避免制造新的孤立标题。
      out:insert(pandoc.RawBlock('latex', '\\FloatBarrier\\needspace{160pt}'))
    end
    out:insert(b)
  end
  return out
end