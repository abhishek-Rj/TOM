import { useCallback, useEffect, useRef, useState } from "react";

const DESKTOP = "(min-width: 768px)";

/** Open state of the phone menu: scroll lock, Escape and a focus trap. */
export function useMenu() {
  const [open, setOpen] = useState(false);
  const barRef = useRef<HTMLDivElement>(null);
  const buttonRef = useRef<HTMLButtonElement>(null);

  /** Close and hand focus back to the button that opened it. */
  const dismiss = useCallback(() => {
    setOpen(false);
    buttonRef.current?.focus({ preventScroll: true });
  }, []);

  useEffect(() => {
    if (!open) return;

    const root = document.documentElement;
    root.style.overflow = "hidden";

    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") return dismiss();
      if (event.key !== "Tab" || !barRef.current) return;

      const items = [...barRef.current.querySelectorAll<HTMLElement>("a[href], button")];
      const last = items.length - 1;
      const at = items.indexOf(document.activeElement as HTMLElement);
      const next = event.shiftKey ? (at <= 0 ? last : at - 1) : at === last ? 0 : at + 1;
      event.preventDefault();
      items[next]?.focus();
    };
    // The menu does not exist on desktop, so do not leave the page locked.
    const desktop = window.matchMedia(DESKTOP);
    const onResize = () => desktop.matches && setOpen(false);

    document.addEventListener("keydown", onKeyDown);
    desktop.addEventListener("change", onResize);
    return () => {
      root.style.overflow = "";
      document.removeEventListener("keydown", onKeyDown);
      desktop.removeEventListener("change", onResize);
    };
  }, [open, dismiss]);

  return { open, barRef, buttonRef, dismiss, close: () => setOpen(false), toggle: () => setOpen((value) => !value) };
}
