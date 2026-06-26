# Final Exam Question Bank Workflow

## Intake

Collect these materials before generating the bank:

- Past exam papers and answer sheets.
- Course PPT/PPTX and exported PDF slides.
- Teacher review PDFs or summary handouts.
- Scanned papers or phone images.
- Existing notes, previous generated handouts, and old LaTeX drafts.

For scanned files, first determine whether text extraction works. If OCR is unreliable, mark extracted questions as `状态：待核` and keep the scan page reference.

## Recommended Modules

For computer organization:

- `ZL`: instruction system, addressing, memory access count, PC-relative offset.
- `IO`: I/O system, interrupt priority, masks, DMA, trace tables.
- `YS`: arithmetic methods, complement, Booth, floating point, normalization.
- `CC`: memory, SRAM/DRAM, expansion, decoding, cache fields.
- `ZX`: bus, serial frame, parity, bandwidth, timing.
- `CPU`: CPU datapath, micro-operations, microprogramming, control store.
- `ZXBT`: special supplements, Hamming code, pipeline, CPI/MIPS.

For assembly and interface technology:

- `HB-8086`: physical address, segment defaults, addressing forms.
- `HB-INS`: instruction legality, flags, shifts, jumps.
- `HB-DATA`: pseudo-instructions, DB/DW/DD, DUP, `$`, little-endian layout.
- `HB-PROG`: loops, branches, subroutines, DOS interrupts, program reading.
- `HB-IO`: I/O decoding, IN/OUT, address ranges.
- `HB-8254`: modes, control word, count initial value, cascade.
- `HB-8255`: modes, ports, control word, PC bit set/reset.
- `HB-8259`: ICW/OCW, vector table, IRR/ISR/IMR, EOI, cascade.
- `HB-ADDA`: ADC0809, DAC0832, sampling, voltage conversion.
- `HB-BUS`: serial communication, RS-232/485, USB, PCI.

## Item Template

Use a compact marker block when creating or revising questions:

```text
ID：ZL-01
来源：2024A / 2025B / PPT第7章 / 课本第4章 / 自编变式
考点：相对寻址与访存次数
状态：已核 / 待核
```

The visible PDF can hide these markers if the final handout should stay clean, but the source file should keep them.

## Build And Review Loop

1. Draft or revise `main.tex`.
2. Compile with XeLaTeX.
3. Check the log for missing Chinese characters and real errors.
4. Export preview images for representative pages.
5. Fix layout and content errors.
6. Recompile and keep the final PDF separate from build artifacts.

## Common Fixes

- `Missing character` with Chinese: move Chinese out of `\texttt`, math mode, or Latin-only table cells; use normal Chinese text or `\textrm`.
- Repeated answer drift: keep question and answer IDs identical and generate separate versions from one source.
- Too many weak questions: merge duplicates and keep the version closest to the exam source.
- Hard-to-review directory: move aux/log/toc/out into `build/`, raw sources into `source/`, and final PDFs into `final/`.
