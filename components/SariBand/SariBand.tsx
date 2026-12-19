import { SariPattern } from "@/components/SariPattern";
import styles from "./SariBand.module.css";

/** `height` is the desktop height, `phoneHeight` the one below 768px. */
export function SariBand({ height = 24, phoneHeight = 18 }: { height?: 24 | 48; phoneHeight?: 18 | 26 }) {
  return (
    <>
      <SariPattern direction="band" height={height} className={styles.wide} />
      <SariPattern direction="band" height={phoneHeight} className={styles.narrow} />
    </>
  );
}
