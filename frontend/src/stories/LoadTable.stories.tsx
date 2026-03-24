import type { Meta, StoryObj } from "@storybook/react";
import { LoadTable } from "../features/loads/LoadTable";

const meta: Meta<typeof LoadTable> = {
  title: "Loads/LoadTable",
  component: LoadTable
};

export default meta;
type Story = StoryObj<typeof LoadTable>;

export const Default: Story = {
  args: {
    loads: [
      {
        id: "1",
        origin_city: "Tashkent",
        destination_city: "Bukhara",
        cargo_type: "Food",
        required_truck_type: "REEFER",
        weight: 8000,
        price_offered: 1100,
        status: "BIDDING",
        activeBidCount: 3
      }
    ],
    onAcceptBid: () => undefined
  }
};
