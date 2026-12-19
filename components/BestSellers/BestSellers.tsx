import { ProductRow } from "@/components/ProductRow";
import { links } from "@/lib/links";
import type { Product } from "@/lib/products";
import styles from "./BestSellers.module.css";

export function BestSellers({ products }: { products: Product[] }) {
  const half = Math.ceil(products.length / 2);
  const columns = [products.slice(0, half), products.slice(half)];

  return (
    <section id="snacks" className={styles.section}>
      <div className={styles.head}>
        <h2 className={styles.title}>What our people love most</h2>
        <a className={styles.all} href={links.products}>See all snacks</a>
      </div>
      <div className={styles.columns}>
        {columns.map((column, index) => (
          <div key={index}>
            {column.map((product) => (
              <ProductRow key={product.id} product={product} />
            ))}
          </div>
        ))}
      </div>
    </section>
  );
}
