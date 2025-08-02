export interface NewsArticle {
  id: number;
  title: string;
  content: string;
  summary?: string;
  source: string;
  url: string;
  published_at: string;
  created_at: string;
  updated_at: string;
  sentiment_score?: number;
  sentiment_label?: string;
  economic_theme?: string;
  impact_magnitude?: number;
  confidence_score?: number;
  is_processed: boolean;
  processing_errors?: any;
  author?: string;
  category?: string;
  tags?: string[];
  language: string;
}

export interface NewsImpact {
  news_id: number;
  stock_symbol: string;
  confidence_score: number;
  impact_direction: "positive" | "negative" | "neutral";
  impact_magnitude: number;
  predicted_price_change: number;
  affected_sectors: string[];
}

export interface NewsFilter {
  sources?: string[];
  categories?: string[];
  date_range?: {
    start: string;
    end: string;
  };
  sentiment?: "positive" | "negative" | "neutral";
  impact_threshold?: number;
}
