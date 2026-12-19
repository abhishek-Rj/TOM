import { SariPattern } from "@/components/SariPattern";
import styles from "./SariSide.module.css";

export function SariSide() {
  return (
    <div className={styles.side}>
      <SariPattern direction="side" height="100%" style={{ position: "absolute", inset: 0 }} />
    </div>
  );
}
