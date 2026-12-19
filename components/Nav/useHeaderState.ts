import { useEffect, useRef, useState, type FocusEvent, type PointerEvent } from "react";

export type HeaderState = "top" | "compact" | "open";


export function useHeaderState() {
  const sentinelRef = useRef<HTMLDivElement>(null);
  const barRef = useRef<HTMLElement>(null);
  const toggleRef = useRef<HTMLButtonElement>(null);
  const [floating, setFloating] = useState(false);
  const [open, setOpen] = useState(false);
  useEffect(() => {
    const sentinel = sentinelRef.current;
    if (!sentinel) return;

    /*
     * The sentinel covers the first few pixels of the page. Float once it has
     * scrolled away, return only when all of it is back, so nothing flickers.
     */
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.intersectionRatio === 0) {
          setFloating(true);
          // Start small even if the pointer is resting on the header.
          setOpen(Boolean(barRef.current?.querySelector(":focus-visible")));
        } else if (entry.intersectionRatio >= 0.99) {
          setFloating(false);
          setOpen(false);
        }
      },
      { threshold: [0, 0.99] },
    );
    observer.observe(sentinel);
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    if (!floating || !open) return;

    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      // Focus must not stay on a link that is about to be hidden.
      if (barRef.current?.contains(document.activeElement)) toggleRef.current?.focus();
      setOpen(false);
    };
    const onOutside = (event: Event) => {
      if (!barRef.current?.contains(event.target as Node)) setOpen(false);
    };

    document.addEventListener("keydown", onKeyDown);
    document.addEventListener("pointerdown", onOutside);
    return () => {
      document.removeEventListener("keydown", onKeyDown);
      document.removeEventListener("pointerdown", onOutside);
    };
  }, [floating, open]);

  const leaves = (event: FocusEvent) => !event.currentTarget.contains(event.relatedTarget);

  const state: HeaderState = !floating ? "top" : open ? "open" : "compact";

  return {
    state,
    sentinelRef,
    barRef,
    toggleRef,
    barProps: {
      onPointerEnter: (event: PointerEvent) => {
        if (event.pointerType === "mouse") setOpen(true);
      },
      onPointerLeave: (event: PointerEvent) => {
        // Keep it open while a keyboard user is inside.
        if (event.pointerType === "mouse" && !barRef.current?.querySelector(":focus-visible")) setOpen(false);
      },
      onFocus: (event: FocusEvent) => {
        if (leaves(event)) setOpen(true);
      },
      onBlur: (event: FocusEvent) => {
        if (leaves(event)) setOpen(false);
      },
    },
    /** `fromKeyboard` toggles; a tap or click only ever opens. */
    pressToggle: (fromKeyboard: boolean) => setOpen((value) => (fromKeyboard ? !value : true)),
  };
}
