export interface Stock {
  id: number;
  symbol: string;
  company_name: string;
  sector: string;
  industry: string;
  market_cap?: number;
  current_price?: number;
  price_updated_at?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
  exchange: string;
  country: string;
  description?: string;
  website?: string;
  employees?: number;
}

export interface StockPrice {
  id: number;
  stock_id: number;
  date: string;
  open_price?: number;
  high_price?: number;
  low_price?: number;
  close_price: number;
  volume?: number;
  created_at: string;
}

export interface StockMatch {
  stock: Stock;
  confidence_score: number;
  impact_direction: "positive" | "negative" | "neutral";
  predicted_change: number;
  affected_by_news: number[];
}
