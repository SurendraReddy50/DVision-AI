# Hard Document Benchmark

## Technical Research Note: OCR, Equations, Complex Tables and Mixed Layout

This document is intentionally difficult. It combines a scanned-style image page, dense multi-column content, nested tables, mathematical notation rendered as text, a diagram-like figure, footnotes, and inconsistent visual hierarchy. The benchmark is intended to expose differences in OCR, layout detection, reading order, and table reconstruction.

## 1. Experimental Setup

The experiment compares two document-processing pipelines. Each pipeline receives the same PDF without manually supplied layout hints. The extracted result is evaluated for text fidelity, structure, ordering, and preservation of numerical information.

## Equation Test

$$
\mathsf { E } = \mathsf { m c } ^ { 2 }
$$

A second expression is included as plain PDF text: $\mathsf { f } ( \mathsf { x } ) = \mathsf { j } \varXi \equiv \mathsf { f } ( - \mathsf { f } ^ { 2 } )$ dt.

## 2. Nested/Structured Table Test

<table><tr><td rowspan=1 colspan=1>Group</td><td rowspan=1 colspan=1>Metric</td><td rowspan=1 colspan=1>2025</td><td rowspan=1 colspan=1>2026</td></tr><tr><td rowspan=1 colspan=1>A</td><td rowspan=1 colspan=1>Precision</td><td rowspan=1 colspan=1>0.941</td><td rowspan=1 colspan=1>0.963</td></tr><tr><td rowspan=1 colspan=1>A</td><td rowspan=1 colspan=1>Recall</td><td rowspan=1 colspan=1>0.918</td><td rowspan=1 colspan=1>0.952</td></tr><tr><td rowspan=1 colspan=1>B</td><td rowspan=1 colspan=1>Precision</td><td rowspan=1 colspan=1>0.887</td><td rowspan=1 colspan=1>0.921</td></tr><tr><td rowspan=1 colspan=1>B</td><td rowspan=1 colspan=1>Recall</td><td rowspan=1 colspan=1>0.902</td><td rowspan=1 colspan=1>0.934</td></tr></table>

## 3. Dense Technical Content

When a parser processes technical literature, small structural mistakes can become large semantic errors. A value such as 0.963 must not become 0963, a superscript in an equation should not be silently dropped, and a footnote should not be inserted into the middle of a sentence. Column-aware reading order is equally important because a two-column paper normally reads down the left column before continuing at the top of the right column.

## Column A

The first analytical path examines extraction quality. Token-level errors are counted separately from structural errors. A paragraph containing a misplaced heading is structurally incorrect even if every word is present.

## Column B

The second analytical path examines visual relationships. Figures should remain associated with captions, and table cells should retain row and column boundaries.

## 4. OCR Challenge Page

The following paragraph intentionally uses characters that are often confused by OCR: O/0, I/1/l, S/5, B/8, and rn/m. Test whether the extracted text preserves them correctly: Model O1 uses batch B08; sample ID is 10l5; reference code is S5O0; sequence rn-01.

Footnote 1: This note is intentionally short but should remain separate from the main paragraph.

## 5. Final Evaluation Checklist

Check the extracted output for: (a) complete text, (b) correct reading order, (c) table structure, (d) figure/caption association, (e) equations and special characters, (f) OCR accuracy, (g) headers and footers, and (h) page boundaries.

## Expected difficulty: HIGH

A strong result should preserve both the information and enough structure to support downstream RAG, search, summarization, and question answering systems.