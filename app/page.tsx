import { BestSellers } from "@/components/BestSellers";
import { ClosingCta } from "@/components/ClosingCta";
import { Hero } from "@/components/Hero";
import { ImpactSection } from "@/components/ImpactSection";
import { SariBand } from "@/components/SariBand";
import { StorySection } from "@/components/StorySection";
import { getProducts } from "@/lib/products";

export default async function HomePage() {
  const products = await getProducts();

  return (
    <>
      <Hero products={products} />
      <StorySection />
      <SariBand />
      <BestSellers products={products} />
      <ImpactSection />
      <ClosingCta />
    </>
  );
}
