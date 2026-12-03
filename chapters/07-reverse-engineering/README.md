# অধ্যায় ৭: Reverse Engineering Fundamentals
## Source Code ছাড়াই Program-এর ভেতরের যুক্তি বোঝা

কোনো Program-এর Source Code তোমার হাতে নেই। শুধু একটি Executable File আছে। তবু জানতে হবে Program-টি কী করে, কোন Library ব্যবহার করে, কোথা থেকে শুরু হয় এবং কোন পরিস্থিতিতে কী আচরণ করে।

এই কাজের নাম Reverse Engineering। এখানে আমরা Binary File-কে পর্যবেক্ষণ করে তার গঠন ও আচরণ বোঝার চেষ্টা করি। Software Debugging, Malware Analysis, Compatibility Research এবং Security Assessment-এ Reverse Engineering গুরুত্বপূর্ণ।

এই অধ্যায়ে Linux ELF Binary, Disassembly, Symbol, Debugger এবং Ghidra-এর ভিত্তি শেখা হবে। সব Analysis নিজের তৈরি বা আইনসম্মতভাবে ব্যবহারের অনুমতিপ্রাপ্ত Program-এ করবে।

## শেখার লক্ষ্য

- Reverse Engineering কী এবং কেন প্রয়োজন ব্যাখ্যা করতে পারবে।
- Source Code, Assembly ও Machine Code-এর সম্পর্ক বুঝবে।
- ELF File-এর মৌলিক Structure চিনতে পারবে।
- Symbol, Section, Segment ও Entry Point-এর পার্থক্য বুঝবে।
- Disassembly ও Decompilation-এর সীমাবদ্ধতা ব্যাখ্যা করতে পারবে।
- GDB ও Ghidra দিয়ে নিজের Program বিশ্লেষণ করতে পারবে।
- একটি ছোট Binary Inspection Report তৈরি করতে পারবে।

## ১. Reverse Engineering কী?

Forward Engineering-এ Source Code থেকে Build করে Executable তৈরি করা হয়। Reverse Engineering-এ Executable বা Binary থেকে Program-এর Structure ও Behavior সম্পর্কে ধারণা তৈরি করা হয়।

```mermaid
flowchart LR
    A["Source Code"] --> B["Compiler / Linker"]
    B --> C["Executable Binary"]
    C --> D["Disassembly"]
    C --> E["Decompilation"]
    D --> F["Analyst Interpretation"]
    E --> F
    F --> G["Program Behavior Model"]
```

Reverse Engineering মানে সবসময় Original Source Code ফিরিয়ে পাওয়া নয়। Compiler Optimization, Symbol Stripping এবং Information Loss-এর কারণে Decompiled Code মূল Source Code-এর মতো নাও হতে পারে।

## ২. Source Code থেকে Machine Code

C-এর মতো High-level Language মানুষের জন্য তুলনামূলকভাবে সহজ। CPU Machine Instruction চালায়। Compiler Source Code-কে Machine Code-এ রূপান্তর করে।

একটি ছোট উদাহরণ:

```c
int add(int a, int b) {
    return a + b;
}
```

Compiler Architecture অনুযায়ী এই Function-এর জন্য Assembly Instruction তৈরি করতে পারে। x86-64, ARM64 বা অন্য Architecture-এ Instruction আলাদা হবে। তাই কোনো Disassembly পড়ার আগে Binary কোন Architecture-এর, তা জানতে হবে।

**Assembly** হলো Machine Instruction-এর Human-readable Representation।

**Disassembly** হলো Machine Code থেকে সম্ভাব্য Assembly Instruction তৈরি করা।

**Decompilation** হলো Binary থেকে High-level Code-এর মতো একটি Representation তৈরি করার চেষ্টা। এটি অনুমাননির্ভর এবং Original Source-এর হুবহু পুনরুদ্ধার নয়।

## ৩. ELF: Linux Executable-এর গঠন

Linux-এ প্রচলিত Executable ও Object File Format হলো ELF (Executable and Linkable Format)। ELF Header-এ File Class, Byte Order, Machine Architecture, Entry Point এবং অন্যান্য তথ্য থাকে।

ELF File-এ Section ও Segment-এর ধারণা আছে।

- **Section:** Linker ও Tooling-এর জন্য Code, Data, Symbol ইত্যাদি যৌক্তিকভাবে সাজায়।
- **Segment:** Loader-এর জন্য File-এর কোন অংশ Memory-তে কীভাবে Map হবে তা বর্ণনা করে।
- **Symbol Table:** Function বা Variable-এর নাম ও সংশ্লিষ্ট তথ্য রাখতে পারে; Stripped Binary-তে এটি অনুপস্থিত বা সীমিত হতে পারে।
- **Entry Point:** Program Execution-এর প্রাথমিক Entry Address।

```mermaid
flowchart TD
    A["ELF File"]
    A --> B["ELF Header"]
    A --> C["Program Header Table"]
    A --> D["Section Header Table"]
    C --> E["Loadable Segments"]
    D --> F[".text / Code"]
    D --> G[".data / Initialized Data"]
    D --> H[".bss / Zero-initialized Data"]
    D --> I[".symtab / Symbols (if present)"]
```

Section ও Segment এক জিনিস নয়। Section Header Table না থাকলেও কোনো ELF File Loadable হতে পারে; Loader মূলত Program Header Table ব্যবহার করে।

### ELF পরীক্ষা

```bash
file ./demo
readelf -h ./demo
readelf -l ./demo
readelf -S ./demo
readelf -s ./demo
```

- `-h`: ELF Header
- `-l`: Program Header ও Segment
- `-S`: Section
- `-s`: Symbol Table

## ৪. Symbol ও Stripped Binary

Compiler/Linker অনেক সময় Function ও Variable-এর নাম Symbol Table-এ রাখে। Debug Build-এ অতিরিক্ত Debug Information-ও থাকতে পারে। Release Build-এ Symbol Strip করা হলে Function Name হারিয়ে যেতে পারে।

এতে Binary-এর আচরণ বদলায় না, কিন্তু Analysis কঠিন হয়।

তুলনা করতে পারো:

```bash
gcc -g demo.c -o demo-debug
gcc -O2 demo.c -o demo-optimized
file demo-debug demo-optimized
readelf -s demo-debug
readelf -s demo-optimized
```

Optimization-এর কারণে Function Inline হতে পারে, Variable Register-এ থাকতে পারে, এমনকি কিছু Code পুরোপুরি বাদও যেতে পারে। তাই Disassembly-কে Source Code-এর সরল অনুবাদ ধরে নেওয়া যাবে না।

## ৫. Disassembly পড়ার প্রাথমিক কৌশল

প্রথমে একটি ছোট Function-এর Assembly দেখো:

```bash
gcc -S -O0 demo.c -o demo.s
less demo.s
```

তারপর Executable-এর Disassembly:

```bash
objdump -d ./demo | less
```

শুরুতে কয়েকটি ধারণা জানলেই চলবে:

- **Instruction:** CPU-কে দেওয়া একটি কাজের নির্দেশ।
- **Register:** CPU-র ভেতরের দ্রুত Storage।
- **Move/Load/Store:** Data স্থানান্তরের Instruction।
- **Arithmetic:** যোগ, বিয়োগ ইত্যাদি।
- **Compare/Branch:** শর্ত অনুযায়ী Execution-এর পথ বদলানো।
- **Call/Return:** Function-এ যাওয়া ও ফিরে আসা।

Instruction-এর নাম Architecture অনুযায়ী আলাদা। x86-64-এর Instruction দেখে ARM64-এর Program বোঝা যাবে না।

## ৬. GDB দিয়ে Runtime Behavior বোঝা

Disassembly Static View দেয়; Debugger Runtime-এ Program-এর State দেখতে সাহায্য করে।

```bash
gcc -g -O0 demo.c -o demo
gdb ./demo
```

GDB-তে:

```gdb
break main
run
disassemble main
info registers
step
next
bt
quit
```

শুধু Assembly মুখস্থ করার চেষ্টা করো না। একটি Source Function-এর সঙ্গে তার Disassembly মিলিয়ে দেখো। Function Call, Return এবং Conditional Branch কীভাবে প্রকাশ পেয়েছে, সেটি বোঝো।

## ৭. Ghidra দিয়ে Static Analysis

Ghidra একটি Software Reverse Engineering Framework। এটি Binary Import করে Disassembly, Function Discovery, Cross-reference এবং Decompiler View দিতে পারে।

প্রাথমিক Workflow:

```mermaid
flowchart TD
    A["নিজের তৈরি Binary Import"] --> B["Architecture ও Format যাচাই"]
    B --> C["Auto Analysis"]
    C --> D["Functions ও Strings পর্যালোচনা"]
    D --> E["Cross References অনুসরণ"]
    E --> F["Decompiler View"]
    F --> G["Hypothesis তৈরি"]
    G --> H["GDB দিয়ে প্রয়োজন হলে Runtime যাচাই"]
```

Decompiler-এর Output C-এর মতো দেখালেও সেটি Original Source নয়। Variable Name অনুমান করে তৈরি হতে পারে, Type ভুল হতে পারে, Control Flow জটিলভাবে উপস্থাপিত হতে পারে।

## ৮. Static ও Dynamic Reverse Engineering

| পদ্ধতি | কী দেখা যায় | সীমাবদ্ধতা |
|---|---|---|
| Static | Binary Structure, Instructions, Strings, References | Runtime State দেখা যায় না |
| Dynamic | Register, Memory, Branch, Function Call | নির্দিষ্ট Execution Path-ই দেখা হয় |
| Combined | Static Hypothesis + Runtime Evidence | সময় ও দক্ষতা বেশি লাগে |

একটি Binary-তে কোনো Function আছে মানেই সেটি সবসময় Execute হবে না। আবার একটি Execution Path-এ Function না চলা মানেই Function অপ্রয়োজনীয় নয়।

## Hands-on Lab

### Lab A: নিজের ELF Binary তৈরি

একটি ছোট C Program লিখো, যাতে:
- দুটি Integer যোগ করে
- একটি Conditional Branch থাকে
- একটি আলাদা Function Call হয়

Debug Build ও Optimized Build তৈরি করো। `file`, `readelf` এবং `objdump` দিয়ে তুলনা করো।

### Lab B: GDB

`main` এবং নিজের Function-এ Breakpoint বসাও। Function Call-এর আগে-পরে Register ও Backtrace পর্যবেক্ষণ করো। Debug Build ও Optimized Build-এ পার্থক্য নোট করো।

### Lab C: Ghidra

নিজের তৈরি Binary Import করো। Function List, Strings, Cross-reference এবং Decompiler View দেখো। একটি Function-এর High-level উদ্দেশ্য নিজের ভাষায় লিখো। Decompiler-এর প্রতিটি Line Original Source ধরে নিও না।

## Mini Project: ELF Inspector

একটি Read-only Command-line Tool তৈরি করো, যা একটি ELF File থেকে নিচের তথ্য দেখাবে:

- ELF Class: 32-bit বা 64-bit
- Endianness
- Machine Architecture
- Entry Point
- Section Count ও Section Name
- Program Header Count
- Symbol Table আছে কি না

Tool-টি File Execute করবে না। Input File malformed হলে নিরাপদে Error দেবে। নিজে Binary Format Parse করলে Length ও Offset যাচাই করবে; সম্ভব হলে পরিচিত ELF Parsing Library ব্যবহার করো।

### Inspector-এর Flow

```mermaid
flowchart TD
    A["ELF File Path"] --> B["Open Read-only"]
    B --> C["Validate ELF Magic"]
    C --> D{"Header Valid?"}
    D -->|"No"| E["Reject with Clear Error"]
    D -->|"Yes"| F["Read Class & Endianness"]
    F --> G["Parse Header / Tables"]
    G --> H["Bounds Check"]
    H --> I["Structured Report"]
```

## সাধারণ ভুল ধারণা

1. **Decompiler Original Source Code ফিরিয়ে দেয়।** না; এটি অনুমানভিত্তিক High-level Representation তৈরি করে।
2. **Symbol না থাকলে Binary বোঝা অসম্ভব।** কঠিন হয়, অসম্ভব নয়।
3. **একটি Function Name তার কাজ নিশ্চিত করে।** Name বিভ্রান্তিকর হতে পারে; Behavior যাচাই করো।
4. **Disassembly সবসময় একই হবে।** Architecture, Tool, Options ও Code/Data Boundary অনুযায়ী Output বদলাতে পারে।
5. **Static Analysis-এ Function দেখলেই সেটি Runtime-এ চলে।** Execution Path আলাদা বিষয়।

## নিজেকে যাচাই করো

1. Reverse Engineering ও Decompilation-এর পার্থক্য কী?
2. ELF Section ও Segment কেন আলাদা?
3. Stripped Binary বিশ্লেষণ কঠিন হয় কেন?
4. Compiler Optimization Disassembly-কে কীভাবে প্রভাবিত করে?
5. Decompiler Output-কে Original Source ধরে নেওয়া ঠিক নয় কেন?
6. Static Hypothesis Runtime Debugger দিয়ে যাচাই করা উপকারী কেন?

## পরবর্তী অধ্যায়ের প্রস্তুতি

পরবর্তী অধ্যায়ে Defense & Detection শিখব। Reverse Engineering-এ যে File, Function ও Behavior সম্পর্কে ধারণা তৈরি করলে, সেগুলো Detection Engineering-এ কাজে লাগবে। Security Analysis-এর শেষ লক্ষ্য শুধু Program বোঝা নয়, বরং ঝুঁকি কমানোও।

## References

- [System V ABI: ELF](https://refspecs.linuxfoundation.org/elf/elf.pdf)
- [Ghidra](https://ghidra-sre.org/)
- [GNU GDB Manual](https://sourceware.org/gdb/current/onlinedocs/gdb.html)
- [GNU Binutils Documentation](https://sourceware.org/binutils/docs/)
- [Linux man-pages](https://man7.org/linux/man-pages/)
