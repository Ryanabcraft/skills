(() => {
  for (const list of document.querySelectorAll('[data-ui-tabs]')) {
    const tabs = [...list.querySelectorAll('[role=tab]')]
    const panels = tabs.map(tab => document.getElementById(tab.getAttribute('aria-controls')))
    if (!tabs.length || panels.some(panel => !panel)) throw Error('Check tab and panel IDs')
    function activate(index, focus = true) {
      tabs.forEach((tab, i) => {
        tab.setAttribute('aria-selected', String(i === index))
        tab.tabIndex = i === index ? 0 : -1
        panels[i].hidden = i !== index
      })
      if (focus) tabs[index].focus()
    }
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => activate(i))
      tab.addEventListener('keydown', event => {
        const step = getComputedStyle(list).direction === 'rtl' ? -1 : 1
        const keys = {ArrowLeft:i-step, ArrowRight:i+step, Home:0, End:tabs.length-1}
        if (!Object.hasOwn(keys,event.key)) return
        event.preventDefault()
        activate((keys[event.key]+tabs.length)%tabs.length)
      })
    })
    activate(Math.max(0, tabs.findIndex(t => t.getAttribute('aria-selected') === 'true')), false)
  }
  for (const opener of document.querySelectorAll('[data-ui-dialog]')) {
    const dialog = document.getElementById(opener.dataset.uiDialog)
    if (!(dialog instanceof HTMLDialogElement)) throw Error('Check dialog ID')
    opener.addEventListener('click', () => dialog.showModal())
  }
})()
