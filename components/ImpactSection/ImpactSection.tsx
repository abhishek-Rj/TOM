import { PersonCard } from "@/components/PersonCard";
import { people } from "@/lib/people";
import styles from "./ImpactSection.module.css";

export function ImpactSection() {
  return (
    <section className={styles.section}>
      <div className={styles.inner}>
        <div className={styles.head}>
          <h2 className={styles.title}>Every packet pays the woman who made it.</h2>
          <p className={styles.text}>
            When you buy a packet, the money goes back to the kitchen it came from. These are some of the kitchens.
          </p>
        </div>
        <div className={styles.people}>
          {people.map((person, index) => (
            <PersonCard key={person.id} person={person} drop={index * 56} />
          ))}
        </div>
      </div>
    </section>
  );
}
