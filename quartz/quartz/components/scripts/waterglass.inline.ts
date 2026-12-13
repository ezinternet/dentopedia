// 홈(slug=index)에서만 물방울 효과를 켠다. SPA 이동 시 다른 페이지로 가면 정리된다.
// 효과 본체는 static/water/water.js (끄기 스위치 ENABLED 도 그 파일에 있음).
const H2C_URL = "https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"
const loaded = new Map<string, Promise<void>>()

function loadScript(src: string): Promise<void> {
  let p = loaded.get(src)
  if (!p) {
    p = new Promise<void>((resolve, reject) => {
      const s = document.createElement("script")
      s.src = src
      s.async = true
      s.dataset.persist = "true"
      s.onload = () => resolve()
      s.onerror = () => reject(new Error(src))
      document.head.appendChild(s)
    })
    loaded.set(src, p)
  }
  return p
}

document.addEventListener("nav", async () => {
  if (document.body.dataset.slug !== "index") return
  const conn = (navigator as any).connection
  if (conn && conn.saveData) return
  try {
    await loadScript(H2C_URL)
    await loadScript(new URL("static/water/water.js", document.baseURI).href)
  } catch {
    return
  }
  if (document.body.dataset.slug !== "index") return
  const stop = (window as any).__waterGlass?.start?.()
  if (typeof stop === "function") window.addCleanup(stop)
})
