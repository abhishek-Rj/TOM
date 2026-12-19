import { links } from "@/lib/links";
import styles from "./ClosingCta.module.css";

export function ClosingCta() {
  return (
    <section className={styles.section}>
      <div className={styles.strip} />
      <div className={styles.inner}>
        <h2 className={styles.title}>Come and taste it.</h2>
        <p className={styles.text}>
          Pick a packet of thekua or shakarpara. It will be at your door in a few days, made by someone who has been making
          it for years.
        </p>
        <a className={styles.button} href={links.products}>Shop the snacks</a>
      </div>
    </section>
  );
}
