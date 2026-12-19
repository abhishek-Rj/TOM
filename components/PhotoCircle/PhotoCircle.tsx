import Image from "next/image";
import styles from "./PhotoCircle.module.css";

type PhotoCircleProps = {
  src: string;
  alt: string;
  /** Outer diameter on desktop: 124 in the hero row, 152 in lists. Both are 88 on phones. */
  size: 124 | 152;
};

export function PhotoCircle({ src, alt, size }: PhotoCircleProps) {
  return (
    <div className={`${styles.ring} ${size === 124 ? styles.hero : styles.list}`}>
      <Image className={styles.photo} src={src} alt={alt} width={size - 12} height={size - 12} />
    </div>
  );
}
