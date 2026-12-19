import type { CSSProperties } from "react";
import Image from "next/image";
import type { Person } from "@/lib/people";
import styles from "./PersonCard.module.css";

/** `drop` staggers the cards down the row, in pixels. */
export function PersonCard({ person, drop }: { person: Person; drop: number }) {
  const title = `${person.name}, ${person.place}`;

  return (
    <figure className={styles.card} style={{ "--drop": `${drop}px` } as CSSProperties}>
      <div className={styles.frame}>
        <div className={styles.art}>
          <Image className={styles.image} src={person.portrait} alt={title} width={300} height={400} />
        </div>
      </div>
      <figcaption className={styles.caption}>
        <strong className={styles.name}>{title}</strong>
        {person.line}
      </figcaption>
    </figure>
  );
}
