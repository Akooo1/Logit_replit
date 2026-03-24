import type { Meta, StoryObj } from "@storybook/react";
import { BidForm } from "../features/loads/BidForm";

const meta: Meta<typeof BidForm> = {
  title: "Loads/BidForm",
  component: BidForm
};

export default meta;
type Story = StoryObj<typeof BidForm>;

export const Default: Story = {
  args: {
    onSubmit: () => undefined
  }
};
