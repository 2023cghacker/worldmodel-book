document.querySelectorAll('.cart').forEach(figure => {
  const [action, goal] = figure.querySelectorAll('input')
  const select = figure.querySelector('select')
  const svg = figure.querySelector('svg')
  const left = 56, top = 30
  const X = step => left + step * 132
  const Y = position => top + (3.2 - position) * 43
  function simulate(a) {
    const coast = select.selectedIndex === 1
    const alpha = Number(coast ? figure.dataset.coast : figure.dataset.alpha)
    const beta = coast ? 0 : Number(figure.dataset.beta)
    const xs = [0]
    let v = 0.5
    for (let t = 1; t <= 4; t++) {
      v = alpha * v + beta * a
      xs.push(xs[t-1] + v)
    }
    return xs
  }
  function draw() {
    const target = Number(goal.value)
    const chosen = simulate(Number(action.value))
    for (const input of [action, goal]) {
      input.parentNode.querySelector('output').value = Number(input.value).toFixed(1)
    }
    const parts = []
    for (let i = 0; i < 5; i++) {
      parts.push(`<path d="M${X(i)} 22V210" stroke="#375953"/><text x="${X(i)}" y="232">${i} 拍</text>`)
    }
    for (let p = 0; p <= 3; p++) {
      parts.push(`<text x="23" y="${Y(p)+5}">${p}</text>`)
    }
    parts.push(`<path d="M48 ${Y(target)}H611" stroke="#ffbd80" stroke-dasharray="6 5"/>`)
    for (const xs of [simulate(-1),simulate(0),simulate(1),chosen]) {
      const color = xs === chosen ? '#80efd0' : '#779791'
      const points = xs.map((x,i) => X(i)+','+Y(x)).join(' ')
      parts.push(`<polyline points="${points}" stroke="${color}" stroke-width="${xs===chosen ? 4 : 1.5}" fill="none"/>`)
      xs.forEach((x,i) => parts.push(`<circle cx="${X(i)}" cy="${Y(x)}" r="${xs===chosen ? 5 : 2}" fill="${color}"/>`))
    }
    svg.innerHTML = parts.join('')
    const distance = Math.abs(chosen[4]-target)
    figure.querySelector('figcaption').textContent =
      '初速度 0.5，四拍后位置 '+chosen[4].toFixed(2)+'，距目标 '+distance.toFixed(2)+'。'+
      (select.selectedIndex ? '滑行数据无法识别动作效应，三条线重合。' : '亮线为所选动作，灰线为三个对照，橙色虚线为目标。')
  }
  figure.addEventListener('input',draw)
  draw()
})
