export type LoadStatus = "PENDING" | "BIDDING" | "MATCHED" | "IN_TRANSIT" | "DELIVERED";
export type TruckType = "REEFER" | "TILT" | "FLATBED" | "BOX" | "TANKER";

export type Load = {
  id: string;
  origin_city: string;
  destination_city: string;
  cargo_type: string;
  required_truck_type: TruckType;
  weight: number;
  price_offered: number;
  status: LoadStatus;
  activeBidCount?: number;
  contactInfo?: string;
};
