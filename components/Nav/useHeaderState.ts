import { useEffect, useRef, useState } from "react";

export type HeaderState = "top" | "floating";

export function useHeaderState() {
  const sentinelRef = useRef<HTMLDivElement>(null);
  const [state, setState] = useState<HeaderState>("top");

  useEffect(() => {
    const sentinel = sentinelRef.current;
    if (!sentinel) return;

    /*
     * The sentinel covers the first few pixels of the page. Float once it has
     * scrolled away, return only when all of it is back, so nothing flickers.
     */
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.intersectionRatio === 0) setState("floating");
        else if (entry.intersectionRatio >= 0.99) setState("top");
      },
      { threshold: [0, 0.99] },
    );
    observer.observe(sentinel);
    return () => observer.disconnect();
  }, []);

  return { state, sentinelRef };
}
