"""Print the reader, including the initialized figures and a linked contents page."""
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as api:
    browser = api.chromium.launch(channel="msedge")
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto((root / "index.html").as_uri(), wait_until="load")
    assert not errors, errors
    assert page.locator(".lesson").count() == 20
    assert page.locator(".lesson .architecture").count() == 21
    assert page.locator(".media svg, .studio svg").count() == 24
    page.emulate_media(media="print")
    page.evaluate("""() => {
        document.title = '世界模型原理与方法'
        const front = document.createElement('section')
        front.className = 'front'
        front.innerHTML = '<h1>世界模型原理与方法</h1><p>从第一步预测到真机操作</p>'
        document.querySelectorAll('.lesson').forEach((node,i) => {
            const link = document.createElement('a')
            link.href = '#' + node.id
            link.textContent = (i+1).toString().padStart(2,'0') + '　' + node.querySelector('h1').textContent
            front.append(link)
        })
        front.insertAdjacentHTML('beforeend','<p>配套讲义　·　推导、算例、习题与解答、参考文献</p>')
        document.querySelector('main').prepend(front)
        document.querySelectorAll('article').forEach(node => node.hidden=false)
        document.querySelectorAll('.studio,.media,.cart').forEach(node => {
            const values = [...node.querySelectorAll('label')].map(label => {
                const input = label.querySelector('input') || label.control
                const name = [...label.childNodes].find(node => node.nodeType===3 && node.textContent.trim())
                return input?.type==='range' ? name.textContent.trim() + ' ' + input.value : ''
            }).filter(Boolean)
            if(values.length) {
                const legend = document.createElement('div')
                legend.style.cssText = 'font-size:12px;text-align:center'
                legend.textContent = values.join('　')
                node.append(legend)
            }
        })
    }""")
    page.add_style_tag(content="""
        .front h1{margin:30px 0 0;font-size:34pt;color:#006a5f}
        .front p{font-size:15pt;margin:10px 0 24px}
        .front a{display:block;border-bottom:1px solid #dde7e3;line-height:2.15;font-size:11pt}
    """)
    output = page.pdf(prefer_css_page_size=True,
             display_header_footer=True, header_template="<span></span>",
             footer_template='<div style="width:100%;font-size:10px;text-align:center;color:#41615b">世界模型原理与方法　 /　 <span class="pageNumber"></span></div>',
             print_background=True, outline=True, tagged=True)
    browser.close()
    target = root / "世界模型原理与方法.pdf"
    temporary = target.with_suffix(".pdf.tmp")
    temporary.write_bytes(output)
    temporary.replace(target)
