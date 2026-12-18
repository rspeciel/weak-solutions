\documentclass[11pt]{article}

\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage[margin=1in]{geometry}
\usepackage{xcolor}
\usepackage{hyperref}

\hypersetup{
  colorlinks=true,
  linkcolor=blue!55!black,
  citecolor=blue!55!black,
  urlcolor=blue!55!black
}

\newtheorem{theorem}{Theorem}
\newtheorem{proposition}{Proposition}
\newtheorem{lemma}{Lemma}
\newtheorem{question}{Question}
\theoremstyle{definition}
\newtheorem{definition}{Definition}
\newtheorem{problem}{Problem}
\theoremstyle{remark}
\newtheorem{remark}{Remark}

\newcommand{\R}{\mathbb{R}}
\newcommand{\N}{\mathbb{N}}
\newcommand{\Spec}{\operatorname{Spec}}
\newcommand{\singSupp}{\operatorname{sing\,supp}}
\newcommand{\Length}{\operatorname{Lsp}}
\newcommand{\Tr}{\operatorname{Tr}}
\newcommand{\dd}{\,\mathrm{d}}
\newcommand{\nuout}{\nu}

\newcommand{\Status}[1]{\par\smallskip\noindent\textbf{Status: #1.}\ }
\newcommand{\Proved}{\textnormal{\textsc{proved}}}
\newcommand{\Conditional}{\textnormal{\textsc{conditional}}}
\newcommand{\Heuristic}{\textnormal{\textsc{heuristic}}}
\newcommand{\Open}{\textnormal{\textsc{open}}}
\newcommand{\Gap}{\textnormal{\textsc{gap}}}
\newcommand{\Warning}{\textnormal{\textsc{warning}}}
