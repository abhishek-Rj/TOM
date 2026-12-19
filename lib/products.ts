export type Product = {
  id: string;
  name: string;
  /** Label under the photo in the hero row. */
  shortName: string;
  description: string;
  /** Rupees. */
  price: number;
  image: string;
};

/*
 * Copy of the approved design's product list. The live API
 * (https://api.tasteof.mom/api/auth/products) answers anonymous requests with 403.
 * When access exists, fetch inside getProducts() and keep this as the fallback.
 */
const fallbackProducts: Product[] = [
  {
    id: "thekua",
    name: "Thekua",
    shortName: "Thekua",
    description: "Bihar. Wheat, jaggery and ghee, pressed with a wooden mould. Made for Chhath, eaten all year.",
    price: 91,
    image: "/images/products/thekua.jpg",
  },
  {
    id: "anarsa",
    name: "Anarsa",
    shortName: "Anarsa",
    description: "Bihar and Bengal. Rice and jaggery, rolled in poppy seeds. A winter sweet.",
    price: 69,
    image: "/images/products/anarsa.jpg",
  },
  {
    id: "shakarpara",
    name: "Shakarpara",
    shortName: "Shakarpara",
    description: "Across the east. Crisp, lightly sweet, always next to a cup of tea.",
    price: 56,
    image: "/images/products/shakarpara.jpg",
  },
  {
    id: "nimki",
    name: "Nimki",
    shortName: "Nimki",
    description: "Bengal and Bihar. Light, flaky and salted. Dry enough to carry anywhere.",
    price: 69,
    image: "/images/products/nimki.jpg",
  },
  {
    id: "laddoo",
    name: "Makhana Dryfruit Laddoo",
    shortName: "Laddoo",
    description: "Mithila, where makhana grows. Soft, nutty and only a little sweet.",
    price: 101,
    image: "/images/products/laddoo.jpg",
  },
  {
    id: "sattu",
    name: "Chana Sattu",
    shortName: "Sattu",
    description: "Bihar and Jharkhand. Roasted gram, ground fine. Stir it into water or roll it into litti.",
    price: 91,
    image: "/images/products/sattu.jpg",
  },
];

export async function getProducts(): Promise<Product[]> {
  return fallbackProducts;
}
