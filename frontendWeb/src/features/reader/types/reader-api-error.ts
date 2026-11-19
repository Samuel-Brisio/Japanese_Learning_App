
export type ReaderApiErrorCode =
  | "TEXT_NOT_FOUND"
  | "INTERNAL_ERROR";

export interface ReaderApiError {
  httpStatusCode: number;
  errorCode: ReaderApiErrorCode;
  message: string;
}
