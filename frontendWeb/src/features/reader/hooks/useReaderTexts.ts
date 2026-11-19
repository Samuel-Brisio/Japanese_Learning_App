import { useQuery } from "@tanstack/react-query";
import { getReaderTexts } from "../api/reader-api";

export function useReaderTexts(userId: string) {
  return useQuery({
    queryKey: ["reader", "texts", userId],
    queryFn: () => getReaderTexts(userId),
  });
}