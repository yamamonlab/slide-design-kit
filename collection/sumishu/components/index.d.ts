import type { ReactNode, CSSProperties } from 'react';

/** 本文スライドの枠（1920×1080）。既定は親の幅に縮小表示。 */
export interface SlideProps {
  /** 章番号（"02"）。 */
  no?: string;
  /** 章名。目次・中扉と同じ文言。 */
  role?: ReactNode;
  /** 論点の名詞句（明朝 64px）。 */
  title?: ReactNode;
  /** 結論の1文（34px 太字）。 */
  message?: ReactNode;
  /** 左下の出典・注記。 */
  source?: ReactNode;
  /** 右下のページ番号（"03 / 12"）。 */
  page?: ReactNode;
  children?: ReactNode;
  bodyStyle?: CSSProperties;
  /** false で 1920px の実寸のまま描く。 */
  fit?: boolean;
  className?: string;
}
export declare function Slide(props: SlideProps): JSX.Element;

/** 役割行・タイトル・メッセージラインだけの見出し。 */
export interface SlideHeaderProps { no?: string; role?: ReactNode; title?: ReactNode; message?: ReactNode; className?: string; }
export declare function SlideHeader(props: SlideHeaderProps): JSX.Element;

/** 表紙。 */
export interface TitleSlideProps {
  kicker?: ReactNode;
  title: ReactNode;
  subtitle?: ReactNode;
  meta?: ReactNode;
  /** 右側の絵（Person など）。 */
  visual?: ReactNode;
  fit?: boolean;
  className?: string;
}
export declare function TitleSlide(props: TitleSlideProps): JSX.Element;

export type NodeVariant = 'default' | 'focal' | 'ai' | 'store' | 'external' | 'optional';
export type Side = 'r' | 'l' | 't' | 'b';
export type EdgeTone = 'ink' | 'shu' | 'ai' | 'usu';

export interface DiagramNode {
  id: string;
  /** 座標・寸法は 4 の倍数。 */
  x: number; y: number; w: number; h: number;
  name: string;
  sub?: string;
  tag?: string;
  variant?: NodeVariant;
}
export interface DiagramEdge {
  from: string;
  to: string;
  fromSide?: Side;
  toSide?: Side;
  /** 辺の上の位置（0〜1）。同じ辺から N 本出すときは k/(N+1)。 */
  fromAt?: number;
  toAt?: number;
  /** 曲がり角の座標（直角になるように）。 */
  via?: Array<[number, number]>;
  tone?: EdgeTone;
  dashed?: boolean;
  /** 10字まで。 */
  label?: string;
  /** false で矢じりなし。 */
  arrow?: boolean;
}
export interface DiagramZone { x: number; y: number; w: number; h: number; label?: string; }
export interface DiagramNote { x: number; y: number; w: number; text: string; from?: [number, number]; to?: [number, number]; }
export interface LegendItem { label: string; box?: NodeVariant; tone?: EdgeTone; dashed?: boolean; }

/** 4px グリッドの図。直角の接続線、ゾーン、注記、凡例、読み上げ用の title/desc。 */
export interface DiagramProps {
  id?: string;
  width?: number;
  height?: number;
  title: string;
  desc: string;
  nodes: DiagramNode[];
  edges?: DiagramEdge[];
  zones?: DiagramZone[];
  notes?: DiagramNote[];
  legend?: LegendItem[];
  /** true で親の幅に縮小表示。 */
  fit?: boolean;
  className?: string;
}
export declare function Diagram(props: DiagramProps): JSX.Element;

/** 図の箱。Diagram の外でも flex/grid で並べて使える。 */
export interface NodeProps {
  name?: ReactNode;
  sub?: ReactNode;
  tag?: ReactNode;
  variant?: NodeVariant;
  x?: number; y?: number; w?: number; h?: number;
  children?: ReactNode;
  style?: CSSProperties;
  className?: string;
}
export declare function Node(props: NodeProps): JSX.Element;

/** 図に添える注記。from から to へ点線を引く。 */
export interface ChartNote { x: number; y: number; w: number; text: ReactNode; from?: [number, number]; to?: [number, number]; align?: 'left' | 'right' | 'center'; }

export interface BarDatum {
  label: string;
  /** 1系列なら数値、複数系列なら系列の数だけの配列。 */
  value: number | number[];
  /** 値ラベルの表示（省くと value をそのまま表示）。 */
  display?: string | string[];
  /** 区分ラベルの下の補足（利益率など）。 */
  sub?: string;
}

/** 注記と差の矢印を持つ棒グラフ。 */
export interface BarChartProps {
  /** 読み上げ用の題と説明。 */
  title: string;
  desc?: string;
  data: BarDatum[];
  /** 系列。tone は ai（主）・base（比較）・ink。 */
  series?: Array<{ name: string; tone?: 'ai' | 'base' | 'ink' }>;
  /** 1系列のとき、朱で強調する棒の番号。 */
  highlight?: number;
  /** 比べる2本の間に、比較元の高さの破線と朱の矢印を引く。 */
  delta?: { from: number; to: number; text: ReactNode; x?: number; y?: number; w?: number };
  notes?: ChartNote[];
  width?: number;
  height?: number;
  /** 目盛りの最大値（省くとデータの最大値）。 */
  max?: number;
  barWidth?: number;
  plotTop?: number;
  fit?: boolean;
  className?: string;
}
export declare function BarChart(props: BarChartProps): JSX.Element;

/** 出入りを積み上げる滝グラフ。total の段は0から累計まで。 */
export interface WaterfallProps {
  title: string;
  desc?: string;
  steps: Array<{ label: string; value?: number; total?: boolean; display?: string }>;
  /** 朱で強調する段の番号。 */
  highlight?: number;
  notes?: ChartNote[];
  width?: number;
  height?: number;
  barWidth?: number;
  fit?: boolean;
  className?: string;
}
export declare function Waterfall(props: WaterfallProps): JSX.Element;

/** 要点の帯。 */
export interface CalloutProps { label?: ReactNode; children: ReactNode; style?: CSSProperties; className?: string; }
export declare function Callout(props: CalloutProps): JSX.Element;

/** 罫で区切る列挙。 */
export interface RuledListProps { items: ReactNode[]; numbered?: boolean; style?: CSSProperties; className?: string; }
export declare function RuledList(props: RuledListProps): JSX.Element;

/** 状態の札。▲ up／▼ down／◆ hold／done。 */
export interface TagProps { tone?: 'up' | 'down' | 'hold' | 'done' | 'plain'; children: ReactNode; className?: string; }
export declare function Tag(props: TagProps): JSX.Element;

/** 朱の判。焦点の1つに数える。 */
export interface SealProps { children?: ReactNode; label?: string; size?: number; className?: string; }
export declare function Seal(props: SealProps): JSX.Element;

export type PersonName =
  | 'ai-bust' | 'ai-idea' | 'ai-laptop' | 'ai-offer'
  | 'boss-calm' | 'boss-fear' | 'boss-happy' | 'boss-hectic' | 'boss-tired'
  | 'senpai-offer' | 'senpai-rest'
  | 'you-bust' | 'you-cross' | 'you-happy' | 'you-idea' | 'you-offer' | 'you-phone' | 'you-point' | 'you-rest' | 'you-smile' | 'you-walk';

/** 人物の線画。 */
export interface PersonProps { who: PersonName; height?: number; flip?: boolean; alt?: string; style?: CSSProperties; className?: string; }
export declare function Person(props: PersonProps): JSX.Element | null;

/** 人物の言葉。 */
export interface SpeechBubbleProps { who?: PersonName; height?: number; children: ReactNode; style?: CSSProperties; className?: string; }
export declare function SpeechBubble(props: SpeechBubbleProps): JSX.Element;

export interface EquationTerm { who: PersonName; height?: number; label: ReactNode; sub?: ReactNode; }
/** A ＋ B ＝ C の式。 */
export interface EquationProps {
  left: EquationTerm;
  right: EquationTerm;
  result: { eyebrow?: ReactNode; title: ReactNode; seal?: string; body?: string };
  style?: CSSProperties;
  className?: string;
}
export declare function Equation(props: EquationProps): JSX.Element;

/** 使える人物の名前の一覧。 */
export declare const people: PersonName[];
