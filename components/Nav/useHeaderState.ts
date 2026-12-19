import { useEffect, useRef, useState, type FocusEvent, type PointerEvent } from "react";
import { HERO_END_ID } from "@/lib/ids";

export type HeaderState = "top" | "compact" | "open";


export function useHeaderState() {
  const barRef = useRef<HTMLElement>(null);
  const toggleRef = useRef<HTMLButtonElement>(null);
  const [floating, setFloating] = useState(false);
  const [open, setOpen] = useState(false);
  /** True once the drop-in has finished, so later changes may transition. */
  const [settled, setSettled] = useState(false);

  useEffect(() => {
    const sentinel = document.getElementById(HERO_END_ID);
    if (!sentinel) return;

    /*
     * The huge bottom margin makes "not intersecting" mean "scrolled past the top",
     * so a jump from above the sentinel to below it is still reported. Between the
     * two thresholds the state is left alone, which stops flicker.
     */
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.intersectionRatio === 0) {
          const bar = barRef.current;
          setFloating(true);
          setOpen(Boolean(bar?.matches(":hover") || bar?.querySelector(":focus-visible")));
        } else if (entry.intersectionRatio >= 0.99) {
          setFloating(false);
          setOpen(false);
          setSettled(false);
        }
      },
      { rootMargin: "0px 0px 100000px 0px", threshold: [0, 0.99] },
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
    settled,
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
      onAnimationEnd: () => setSettled(true),
    },
    /** `fromKeyboard` toggles; a tap or click only ever opens. */
    pressToggle: (fromKeyboard: boolean) => setOpen((value) => (fromKeyboard ? !value : true)),
  };
}
