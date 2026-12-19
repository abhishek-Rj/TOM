import { HeroPrint } from "@/components/HeroPrint";
import { HERO_END_ID } from "@/lib/ids";
import { SnackRow } from "@/components/SnackRow";
import { links } from "@/lib/links";
import type { Product } from "@/lib/products";
import styles from "./Hero.module.css";

export function Hero({ products }: { products: Product[] }) {
  const startingPrice = Math.min(...products.map((product) => product.price));

  return (
    <div className={styles.wrap}>
      <HeroPrint />
      <section className={styles.hero}>
        <p className={styles.eyebrow}>Homemade in Bihar, Bengal and Odisha</p>
        <h1 className={styles.title}>Made at home in Bihar. Sent to yours.</h1>
        <p className={styles.sub}>
          Thekua, anarsa, shakarpara and laddoo, made by village women from recipes their mothers taught them. Packs start
          at ₹{startingPrice}.
        </p>
        <div className={styles.actions}>
          <a className={styles.button} href={links.snacks}>See the snacks</a>
          <a className={styles.story} href={links.story}>Know our story</a>
        </div>
        <SnackRow products={products} />
      </section>
      <div id={HERO_END_ID} className={styles.end} aria-hidden="true" />
    </div>
  );
}
