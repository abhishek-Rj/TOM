import { useId, type CSSProperties } from "react";

type SariPatternProps = {
  /** "side" is the band rotated a quarter turn. */
  direction: "side" | "band";
  height: number | string;
  style?: CSSProperties;
};

export function SariPattern({ direction, height, style }: SariPatternProps) {
  const id = useId();
  const side = direction === "side";
  const thickness = side ? 56 : Number(height);
  const mid = thickness / 2;
  const lines = [
    { at: 5, color: "var(--paper)", width: 2 },
    { at: 10, color: "var(--gold)", width: 1 },
    { at: thickness - 10, color: "var(--gold)", width: 1 },
    { at: thickness - 5, color: "var(--paper)", width: 2 },
  ];
  const [cx, cy] = side ? [mid, 15] : [15, mid];

  return (
    <svg width="100%" height={height} aria-hidden="true" style={{ display: "block", ...style }}>
      <defs>
        <pattern id={id} width={side ? 56 : 30} height={side ? 30 : thickness} patternUnits="userSpaceOnUse">
          {lines.map(({ at, color, width }) => (
            <line
              key={at}
              x1={side ? at : 0}
              y1={side ? 0 : at}
              x2={side ? at : 30}
              y2={side ? 30 : at}
              stroke={color}
              strokeWidth={width}
            />
          ))}
          <polygon
            points={`${cx},${cy - 8} ${cx + 8},${cy} ${cx},${cy + 8} ${cx - 8},${cy}`}
            fill="none"
            stroke="var(--paper)"
            strokeWidth={1.6}
          />
          <circle cx={cx} cy={cy} r={2} fill="var(--gold)" />
        </pattern>
      </defs>
      <rect width="100%" height="100%" fill="var(--red)" />
      <rect width="100%" height="100%" fill={`url(#${id})`} />
    </svg>
  );
}
