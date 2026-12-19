import Image from "next/image";
import styles from "./HeroPrint.module.css";

export function HeroPrint() {
  return (
    <Image className={styles.print} src="/images/hero/hero-print.svg" alt="" aria-hidden="true" width={1328} height={1000} preload />
  );
}
