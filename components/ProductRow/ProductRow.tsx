import { PhotoCircle } from "@/components/PhotoCircle";
import { links } from "@/lib/links";
import type { Product } from "@/lib/products";
import styles from "./ProductRow.module.css";

export function ProductRow({ product }: { product: Product }) {
  return (
    <article className={styles.row}>
      <PhotoCircle src={product.image} alt={product.name} size={152} />
      <div className={styles.body}>
        <h3 className={styles.name}>{product.name}</h3>
        <p className={styles.text}>{product.description}</p>
        <div className={styles.buy}>
          <span className={styles.price}>₹{product.price}</span>
          <a className={styles.add} href={links.products} aria-label={`Add to cart: ${product.name}`}>
            Add to cart
          </a>
        </div>
      </div>
    </article>
  );
}
