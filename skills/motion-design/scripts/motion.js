(() => {
  const clamp = x => Math.max(0, Math.min(1, x))
  const ramp = (t, start, duration) => clamp((t - start) / duration)
  const ease = x => x * x * (3 - 2 * x)
  const mix = (a, b, p) => a + (b - a) * p
  function spring(t, k = 180, d = 24) {
    if (t <= 0) return 0
    const a = d / 2, w = Math.sqrt(Math.abs(k - a*a))
    if (w < 1e-6) return 1 - Math.exp(-a*t)*(1+a*t)
    if (k > a*a) return 1 - Math.exp(-a*t)*(Math.cos(w*t)+a/w*Math.sin(w*t))
    const slow = -k/(a+w), fast = -a-w
    return 1 - (fast*Math.exp(slow*t)-slow*Math.exp(fast*t))/(fast-slow)
  }
  function track(t, keys, k, d) {
    let v = keys[0][1]
    for (let i=1; i<keys.length; i++)
      v += (keys[i][1]-keys[i-1][1])*spring(t-keys[i][0],k,d)
    return v
  }
  function reveal(t, start, i=0, stagger=.08) {
    const age = t-start-i*stagger
    return {opacity:ramp(age,0,.18), y:36*(1-spring(age,225,30))}
  }
  function pulse(t, hits, decay=.15) {
    let i=hits.length-1
    while(i>=0 && hits[i]>t) i--
    return i<0 ? 0 : Math.exp((hits[i]-t)/decay)
  }
  window.Motion = {clamp, ramp, ease, mix, spring, track, reveal, pulse}
})()
