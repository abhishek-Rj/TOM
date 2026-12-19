import { useId, type CSSProperties } from "react";

type SariPatternProps = {
  /** "side" is the band rotated a quarter turn, "strip" the narrow phone side. */
  direction: "side" | "strip" | "band";
  height: number | string;
  style?: CSSProperties;
  className?: string;
};

export function SariPattern({ direction, height, style, className }: SariPatternProps) {
  const id = useId();
  if (direction === "strip") {
    return (
      <svg className={className} width="100%" height={height} aria-hidden="true" style={style}>
        <defs>
          <pattern id={id} width={18} height={26} patternUnits="userSpaceOnUse">
            {[3, 15].map((x) => (
              <line key={x} x1={x} y1={0} x2={x} y2={26} stroke="var(--paper)" strokeWidth={1.6} />
            ))}
            {[5.5, 12.5].map((x) => (
              <line key={x} x1={x} y1={0} x2={x} y2={26} stroke="var(--gold)" strokeWidth={0.8} />
            ))}
            <polygon points="9,8 13,13 9,18 5,13" fill="none" stroke="var(--paper)" strokeWidth={1.3} />
            <circle cx={9} cy={13} r={1.3} fill="var(--gold)" />
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill="var(--red)" />
        <rect width="100%" height="100%" fill={`url(#${id})`} />
      </svg>
    );
  }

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
    <svg className={className} width="100%" height={height} aria-hidden="true" style={style}>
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
