/** Pages that are not part of this redesign yet point at the live site. */
const LIVE = "https://tasteof.mom";

export const links = {
  home: "/",
  about: `${LIVE}/about`,
  products: `${LIVE}/products`,
  membership: `${LIVE}/subscription`,
  contact: `${LIVE}/contact`,
  cart: `${LIVE}/checkout`,
  snacks: "#snacks",
  story: "#story",
} as const;
