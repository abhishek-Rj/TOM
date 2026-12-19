import { SariPattern } from "@/components/SariPattern";

export function SariBand({ height = 24 }: { height?: 24 | 48 }) {
  return <SariPattern direction="band" height={height} />;
}
