# Reverse Engineering

Executable formats, static/dynamic analysis, disassembly, debugging, software behavior, and binary inspection.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Reverse Engineering Methodology](./foundations/reverse-engineering-methodology/README.md) - Scope, hypotheses, evidence, reproducibility, and safe analysis.
2. [Executable Formats](./foundations/executable-formats/README.md) - ELF, PE, Mach-O, headers, sections, segments, and metadata.
3. [Disassembly & Instruction Analysis](./foundations/disassembly-and-instruction-analysis/README.md) - Instruction decoding, control flow, data references, and function boundaries.
4. [Decompilation & Type Recovery](./foundations/decompilation-and-type-recovery/README.md) - Pseudocode, data types, structures, and decompiler limitations.
5. [Symbols, Linking & Relocations](./foundations/symbols-linking-and-relocations/README.md) - Symbol tables, dynamic linking, imports, exports, and relocation.
6. [Dynamic Analysis & Debugging](./foundations/dynamic-analysis-and-debugging/README.md) - Breakpoints, tracing, runtime state, and controlled execution.

### Techniques

1. [Control-Flow & Data-Flow Analysis](./techniques/control-flow-and-data-flow-analysis/README.md) - Follow branches, references, and values across a binary.
2. [Obfuscation & Packing Analysis](./techniques/obfuscation-and-packing-analysis/README.md) - Identify transformations and reason about analysis obstacles.

### Practice

1. [Ghidra Analysis Workflow](./practice/ghidra-analysis-workflow/README.md) - Build a repeatable static-analysis workflow using Ghidra.
2. [Binary Diffing & Version Analysis](./practice/binary-diffing-and-version-analysis/README.md) - Compare builds and identify meaningful behavioral changes.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
