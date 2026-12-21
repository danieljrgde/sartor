% One-page resume class, built to be read correctly by ATS parsers:
% one column, no tables, no floats, real text everywhere (no text in images).
%
% \documentclass{resume}          % A4 (default)
% \documentclass[letter]{resume}  % US Letter
%
% Every size, color and font lives in theme/*.tex. To tailor one resume
% without touching the template, override them in the preamble of main.tex:
%   \setlength{\pageMarginX}{17bp}       (fit settings: theme/settings.tex)
%   \definecolor{brand}{HTML}{1F6F43}

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{resume}[2026/12/19 One-page ATS-friendly resume]

\DeclareOption{a4}{\PassOptionsToPackage{a4paper}{geometry}}
\DeclareOption{letter}{\PassOptionsToPackage{letterpaper}{geometry}}
\DeclareOption*{\ClassWarning{resume}{Unknown option '\CurrentOption'}}
\ExecuteOptions{a4}
\ProcessOptions\relax

\LoadClass{article}

\input{theme/colors}
\input{theme/fonts}
\input{theme/layout}
\input{theme/settings}

\input{components/entry}
\input{components/section}
\input{components/hero}
\input{components/contact}
\input{components/job}
\input{components/project}
\input{components/degree}
\input{components/skill}
\input{components/keyword}
\input{components/fit-report}

\graphicspath{{assets/}}

% Load last: hyperref must come after the packages it patches.
\RequirePackage{hyperref}
\hypersetup{hidelinks}
