// @ts-ignore
import script from "./scripts/waterglass.inline"
import styles from "./styles/waterglass.scss"
import { QuartzComponent, QuartzComponentConstructor } from "./types"

// 화면에 직접 그리는 요소는 없다. 스크립트가 홈에서만 캔버스와 토글 버튼을 붙인다.
const WaterGlass: QuartzComponent = () => null

WaterGlass.afterDOMLoaded = script
WaterGlass.css = styles

export default (() => WaterGlass) satisfies QuartzComponentConstructor
