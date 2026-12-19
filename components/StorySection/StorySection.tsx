import Image from "next/image";
import styles from "./StorySection.module.css";

export function StorySection() {
  return (
    <section id="story" className={styles.section}>
      <div className={styles.intro}>
        <p className={styles.eyebrow}>Our kitchens</p>
        <h2 className={styles.title}>Made by hand, the way your grandmother would.</h2>
        <p className={styles.text}>
          The women who cook for us learned from their mothers, who learned from theirs. Every batch is made in a home
          kitchen with ghee, jaggery and patience, then packed fresh and sent to you.
        </p>
      </div>
      <div className={styles.frame}>
        <div className={styles.art}>
          {/* Placeholder names, see lib/people.ts */}
          <Image
            className={styles.image}
            src="/images/people/group.svg"
            alt="Sunita Devi, Kavita Kumari and Lakshmi Devi shaping thekua in Madhubani, Bihar"
            width={1000}
            height={500}
          />
        </div>
      </div>
      <p className={styles.caption}>
        Sunita Devi, Kavita Kumari and Lakshmi Devi shaping thekua in Madhubani, Bihar. Ask them how much jaggery and they
        will say, enough.
      </p>
    </section>
  );
}
