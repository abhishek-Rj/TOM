"use client";

import Link from "next/link";
import { SariBand } from "@/components/SariBand";
import { links } from "@/lib/links";
import styles from "./Nav.module.css";
import { useHeaderState } from "./useHeaderState";

export function Nav() {
  const { state, sentinelRef, barRef, toggleRef, barProps, pressToggle } = useHeaderState();

  return (
    <>
      {/* Holds the header's place while it floats, so the page does not jump. */}
      <div className={styles.slot}>
        <div ref={sentinelRef} className={styles.sentinel} aria-hidden="true" />
        <header ref={barRef} className={styles.bar} data-state={state} {...barProps}>
          <div className={styles.panel} aria-hidden="true" />
          <button
            ref={toggleRef}
            type="button"
            className={styles.toggle}
            aria-label="Menu"
            aria-expanded={state === "open"}
            onClick={(event) => pressToggle(event.detail === 0)}
          />
          <nav aria-label="Main" className={`${styles.group} ${styles.start}`}>
            <Link className={styles.link} href={links.home}>Home</Link>
            <a className={styles.link} href={links.about}>About Us</a>
            <a className={styles.link} href={links.products}>Products</a>
          </nav>
          <Link className={styles.logo} href={links.home} aria-label="Taste of Mom, home">
            Taste of Mom
          </Link>
          <nav aria-label="Secondary" className={`${styles.group} ${styles.end}`}>
            <a className={styles.link} href={links.membership}>Membership</a>
            <a className={styles.link} href={links.contact}>Contact</a>
            <a className={styles.cart} href={links.cart} aria-label="Cart">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d="M3 4h2.2l2 11h10.6l1.8-8H6.4" />
                <circle cx="9.5" cy="19.5" r="1.3" />
                <circle cx="17" cy="19.5" r="1.3" />
              </svg>
            </a>
          </nav>
        </header>
      </div>
      <SariBand height={48} />
    </>
  );
}
