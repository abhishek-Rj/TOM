import { SariBand } from "@/components/SariBand";
import styles from "./Footer.module.css";

export function Footer() {
  return (
    <>
      <SariBand />
      <footer className={styles.footer}>
        <span className={styles.logo}>Taste of Mom</span>
        <span>Authentic East Indian snacks, made by village women.</span>
      </footer>
    </>
  );
}
