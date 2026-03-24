import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import type { Load } from "./types";

const API_BASE = `${process.env.NEXT_PUBLIC_API_BASE_URL ?? ""}/api/v1`;

async function getLoads(): Promise<Load[]> {
  const res = await fetch(`${API_BASE}/loads`);
  if (!res.ok) {
    throw new Error("Failed to fetch loads");
  }
  return res.json();
}

export function useLoadsQuery() {
  return useQuery({
    queryKey: ["loads"],
    queryFn: getLoads,
    // Polling is chosen over WebSocket to keep MVP ops simple and deterministic.
    refetchInterval: 5000
  });
}

export function useBidMutation() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: async (input: { load_id: string; bid_price: number; token: string }) => {
      const res = await fetch(`${API_BASE}/loads/bid`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${input.token}`
        },
        body: JSON.stringify({ load_id: input.load_id, bid_price: input.bid_price })
      });
      if (!res.ok) {
        throw new Error("Failed to submit bid");
      }
      return res.json();
    },
    onSuccess: () => client.invalidateQueries({ queryKey: ["loads"] })
  });
}

export function useAcceptBidMutation() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: async (input: { load_id: string; bid_id: string; token: string }) => {
      const res = await fetch(`${API_BASE}/loads/accept-bid`, {
        method: "PATCH",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${input.token}`
        },
        body: JSON.stringify({ load_id: input.load_id, bid_id: input.bid_id })
      });
      if (!res.ok) {
        throw new Error("Failed to accept bid");
      }
      return res.json();
    },
    onSuccess: () => client.invalidateQueries({ queryKey: ["loads"] })
  });
}
