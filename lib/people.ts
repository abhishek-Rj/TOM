export type Person = {
  id: string;
  name: string;
  place: string;
  line: string;
  portrait: string;
};

/*
 * PLACEHOLDER CONTENT. These women, their places and their stories are made up
 * for the concept. Replace them with real, verified people before launch.
 */
export const people: Person[] = [
  {
    id: "sunita",
    name: "Sunita Devi",
    place: "Madhubani, Bihar",
    line: "Makes the thekua. Has cooked this recipe for 22 years.",
    portrait: "/images/people/sunita.svg",
  },
  {
    id: "kavita",
    name: "Kavita Kumari",
    place: "Gaya, Bihar",
    line: "Makes the laddoo. Learned it from her mother in law.",
    portrait: "/images/people/kavita.svg",
  },
  {
    id: "lakshmi",
    name: "Lakshmi Devi",
    place: "Bhagalpur, Bihar",
    line: "Makes the anarsa for Diwali and for the rest of the year.",
    portrait: "/images/people/lakshmi.svg",
  },
];
