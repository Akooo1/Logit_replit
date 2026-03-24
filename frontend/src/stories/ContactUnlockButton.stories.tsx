import type { Meta, StoryObj } from "@storybook/react";
import { ContactUnlockButton } from "../features/loads/ContactUnlockButton";

const meta: Meta<typeof ContactUnlockButton> = {
  title: "Loads/ContactUnlockButton",
  component: ContactUnlockButton
};

export default meta;
type Story = StoryObj<typeof ContactUnlockButton>;

export const Locked: Story = {
  args: {
    status: "BIDDING",
    contactInfo: "+998901234567"
  }
};

export const Unlocked: Story = {
  args: {
    status: "MATCHED",
    contactInfo: "+998901234567"
  }
};
