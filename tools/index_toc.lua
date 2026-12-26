-- 索引的字母分组（原书 ix01.html 的 <div data-type="indexdiv"><h3>A</h3>）
-- 是索引正文内的分组标题，不属于目录：toc01.html 只有一条 "Index"。
-- 这里让它们退出目录与书签，但保留在正文中（索引双栏分组仍需要）。
-- HTML：加 unlisted class，pandoc --toc 会跳过。
-- LaTeX：换成对应的星号小节命令，既不写 .toc 也不生成 hyperref 书签。
-- 用法：pandoc --lua-filter=tools/index_toc.lua（HTML 与 LaTeX 链均挂）

local COMMANDS = {'chapter', 'section', 'subsection', 'subsubsection',
                  'paragraph', 'subparagraph'}
local in_index = false

function Blocks(blocks)
  local out = pandoc.List()
  for _, b in ipairs(blocks) do
    if b.t == 'Header' then
      local title = pandoc.utils.stringify(b.content)
      if title == '索引' then
        in_index = true
      elseif title == '作者简介' then
        in_index = false
      end
      if in_index and b.level > 1 and title:match('^%u$') then
        if FORMAT:match('latex') then
          local cmd = COMMANDS[math.min(b.level, #COMMANDS)]
          out:insert(pandoc.RawBlock('latex', '\\' .. cmd .. '*{' .. title .. '}'))
        else
          b.classes:insert('unlisted')
          out:insert(b)
        end
      elseif b.classes:includes('book-sidebar') then
        if FORMAT:match('html') then
          -- unlisted Header 会连带隐藏后续子树；正文 HTML 不参与目录建树。
          out:insert(pandoc.RawBlock('html', pandoc.write(pandoc.Pandoc({b}), 'html')))
        elseif FORMAT:match('latex') then
          b.classes:insert('unnumbered')
          b.classes:insert('unlisted')
          out:insert(b)
        else
          out:insert(b)
        end
      else
        out:insert(b)
      end
    else
      out:insert(b)
    end
  end
  return out
end
