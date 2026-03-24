import type { Meta, StoryObj } from "@storybook/react";
import { LoadCard } from "../features/loads/LoadCard";

const meta: Meta<typeof LoadCard> = {
  title: "Loads/LoadCard",
  component: LoadCard
};

export default meta;
type Story = StoryObj<typeof LoadCard>;

export const Default: Story = {
  args: {
    load: {
      id: "1",
      origin_city: "Tashkent",
      destination_city: "Samarkand",
      cargo_type: "Textile",
      required_truck_type: "BOX",
      weight: 12000,
      price_offered: 1500,
      status: "BIDDING"
    }
  }
};
