"use client";

import Link from "next/link";
import { useHeaderState } from "@/components/Nav/useHeaderState";
import { SariBand } from "@/components/SariBand";
import { links } from "@/lib/links";
import styles from "./MobileNav.module.css";
import { useMenu } from "./useMenu";

const pages = [
  { label: "Home", href: links.home },
  { label: "About Us", href: links.about },
  { label: "Products", href: links.products },
  { label: "Membership", href: links.membership },
  { label: "Contact", href: links.contact },
];

export function MobileNav() {
  const { state, sentinelRef } = useHeaderState();
  const { open, barRef, buttonRef, dismiss, close, toggle } = useMenu();

  return (
    <div className={styles.phone}>
      <header className={styles.slot}>
        <div ref={sentinelRef} className={styles.sentinel} aria-hidden="true" />
        {open && <div className={styles.veil} onClick={dismiss} aria-hidden="true" />}
        <div
          ref={barRef}
          className={styles.bar}
          data-state={open ? "menu" : state}
          role={open ? "dialog" : undefined}
          aria-modal={open || undefined}
          aria-label={open ? "Menu" : undefined}
        >
          <div className={styles.panel} aria-hidden="true" />
          <div className={styles.scroller}>
            <div className={styles.row}>
              <Link className={styles.logo} href={links.home} aria-label="Taste of Mom, home" onClick={close}>
                Taste of Mom
              </Link>
              <button
                ref={buttonRef}
                type="button"
                className={styles.button}
                aria-label={open ? "Close menu" : "Open menu"}
                aria-expanded={open}
                aria-controls="phone-menu"
                onClick={toggle}
              >
                {open ? (
                  <svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">
                    <path d="M5 5L19 19M19 5L5 19" stroke="currentColor" strokeWidth="2" strokeLinecap="square" />
                  </svg>
                ) : (
                  <span className={styles.lines} aria-hidden="true">
                    <i />
                    <i />
                    <i />
                  </span>
                )}
              </button>
            </div>
            <div id="phone-menu" className={styles.menu} hidden={!open}>
              <nav aria-label="Main" className={styles.list}>
                {pages.map(({ label, href }) => (
                  <a key={label} className={styles.item} href={href} onClick={close}>
                    {label}
                    <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true">
                      <path d="M7 4l8 8-8 8" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="square" />
                    </svg>
                  </a>
                ))}
                <a className={styles.item} href={links.cart} onClick={close}>
                  Cart
                  <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <path d="M3 4h2.2l2 11h10.6l1.8-8H6.4" />
                    <circle cx="9.5" cy="19.5" r="1.3" />
                    <circle cx="17" cy="19.5" r="1.3" />
                  </svg>
                </a>
              </nav>
              <div className={styles.action}>
                <a className={styles.cta} href={links.snacks} onClick={close}>See the snacks</a>
              </div>
            </div>
          </div>
        </div>
      </header>
      <SariBand height={48} phoneHeight={26} />
    </div>
  );
}
