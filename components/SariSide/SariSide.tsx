import { SariPattern } from "@/components/SariPattern";
import styles from "./SariSide.module.css";

export function SariSide() {
  return (
    <div className={styles.side}>
      <SariPattern direction="side" height="100%" className={styles.wide} />
      <SariPattern direction="strip" height="100%" className={styles.narrow} />
    </div>
  );
}
