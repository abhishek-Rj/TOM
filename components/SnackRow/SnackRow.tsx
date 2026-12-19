import { PhotoCircle } from "@/components/PhotoCircle";
import type { Product } from "@/lib/products";
import styles from "./SnackRow.module.css";

export function SnackRow({ products }: { products: Product[] }) {
  return (
    <div className={styles.rules}>
      <ul className={styles.row}>
        {products.map((product) => (
          <li key={product.id} className={styles.snack}>
            <PhotoCircle src={product.image} alt={product.shortName} size={124} />
            <span className={styles.label}>{product.shortName}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
