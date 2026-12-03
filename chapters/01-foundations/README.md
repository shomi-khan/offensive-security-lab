# অধ্যায় ১: Foundations

কম্পিউটারকে বাইরে থেকে ব্যবহার করা আর ভেতরে কীভাবে কাজ করে তা বোঝা এক জিনিস নয়। Security শেখার সময় দ্বিতীয় বিষয়টি অত্যন্ত জরুরি। কোনো দুর্বলতা কেন তৈরি হয়, কোনো Program কীভাবে Memory ব্যবহার করে, Operating System কীভাবে Process চালায়, Network দিয়ে Data কীভাবে যায়, এসবের ভিত্তি এই অধ্যায়ে তৈরি হবে।

## শেখার লক্ষ্য

এই অধ্যায় শেষে তুমি:
- C Program compile ও execute হওয়ার সাধারণ ধাপ ব্যাখ্যা করতে পারবে।
- Variable, Pointer, Array, Struct, Stack ও Heap-এর সম্পর্ক বুঝবে।
- Process, Thread, File Descriptor এবং System Call-এর ধারণা পাবে।
- Linux Terminal ও Permission নিয়ে স্বচ্ছন্দ হবে।
- CPU, Register, Instruction ও Memory Address-এর মৌলিক সম্পর্ক বুঝবে।

## ১.১ C ও কম্পিউটারের ভাষা

C-কে এখানে বেছে নেওয়ার কারণ এটি Low-level detail বোঝার সুযোগ দেয়। C কোডে Pointer, Memory Address এবং Data Layout নিয়ে সরাসরি কাজ করা যায়। Python বা Go দিয়ে অনেক কাজ সহজে করা গেলেও C শেখালে Program ও Operating System-এর মাঝের স্তরটি পরিষ্কার হয়।

একটি C Program সাধারণত Source Code থেকে Preprocessor, Compiler, Assembler এবং Linker-এর ধাপ পেরিয়ে Executable হয়। এরপর Operating System সেটিকে Process হিসেবে চালায়।

```text
source.c
   |
Preprocessor
   |
Compiler
   |
Assembly
   |
Assembler
   |
Object file
   |
Linker + Libraries
   |
Executable
   |
Operating System loads it
   |
Running process
```

শিখবে: integer ও character types, signed/unsigned, arrays, strings, functions, pointers, structs, header files, compilation flags এবং error handling।

## ১.২ Memory-এর ধারণা

একটি Process নিজের Virtual Address Space দেখে। সাধারণভাবে সেখানে Code, Global Data, Heap, Stack এবং Memory-mapped region থাকে। এটি Physical RAM-এর সরাসরি মানচিত্র নয়; Operating System ও CPU-এর Memory Management Unit virtual address-কে physical memory-র সঙ্গে map করতে সাহায্য করে।

- **Stack:** Function call, local variable ও return information-এর জন্য ব্যবহৃত হয়।
- **Heap:** Runtime-এ প্রয়োজনমতো Memory allocate করার জায়গা।
- **Global/Static Data:** Global ও static lifetime-এর variable।
- **Code/Text:** Program instruction।

Stack ও Heap-এর সুনির্দিষ্ট বিন্যাস Architecture, Compiler ও Operating System অনুযায়ী বদলাতে পারে। Diagram-কে ধারণাগত মানচিত্র হিসেবে দেখবে, চিরস্থায়ী Layout হিসেবে নয়।

## ১.৩ Linux ও Operating System

Operating System Process তৈরি, CPU time ভাগ, Memory isolation, File access এবং Device interaction পরিচালনা করে। User Program সাধারণত Kernel-এর সেবা নেয় System Call-এর মাধ্যমে।

শিখবে:
- Process বনাম Thread
- PID ও Parent Process
- File Descriptor
- User mode বনাম Kernel mode
- System Call কী এবং কেন দরকার
- File permission, owner, group
- Environment variable ও exit status

## ১.৪ CPU ও Assembly-এর পরিচয়

CPU instruction execute করে। Register হলো CPU-র ভেতরের অতি দ্রুত ছোট storage। Assembly হলো Machine Instruction-এর human-readable representation। শুরুতে register, instruction pointer, stack pointer, arithmetic instruction, compare, jump, call ও return বোঝাই যথেষ্ট।

## Hands-on Lab

1. একটি ছোট C Program লিখে variable-এর address `&variable` দিয়ে দেখো।
2. Array ও Pointer-এর সম্পর্ক পরীক্ষা করো।
3. Function call-এর আগে-পরে GDB দিয়ে Stack ও Backtrace পর্যবেক্ষণ করো।
4. `ps`, `top`, `ls -l`, `id`, `file`, `strings`, `readelf` ব্যবহার করে দেখো।
5. একই Program `-g` flag দিয়ে compile করে GDB-তে breakpoint বসাও।

উদাহরণ:
```bash
gcc -Wall -Wextra -g -O0 demo.c -o demo
gdb ./demo
```

GDB-তে `break main`, `run`, `next`, `print variable`, `bt` অনুশীলন করো।

## Mini Project: Process Inspector

একটি ছোট Linux utility তৈরি করো, যা ব্যবহারকারীর দেওয়া PID-এর জন্য নিরাপদে উপলভ্য তথ্য দেখাবে: process name, state, parent PID এবং command line। Linux-এর `/proc/<pid>/` interface পড়ার আগে এর documentation বুঝবে। অন্য Process-এর Memory পরিবর্তন বা গোপন তথ্য সংগ্রহ করবে না।

## নিজেকে যাচাই করো

1. Pointer আর Pointer-এর value এক নয় কেন?
2. Stack ও Heap-এর lifetime এবং allocation pattern কীভাবে আলাদা?
3. Process ও Thread-এর মধ্যে কোন Resource ভাগ হয়?
4. User Program সরাসরি Hardware নিয়ন্ত্রণ না করে System Call ব্যবহার করে কেন?
5. Virtual Address আর Physical Address কি একই জিনিস?

## পরবর্তী অধ্যায়ের প্রস্তুতি

Networking অধ্যায়ে যাওয়ার আগে IP address, subnet, TCP, UDP, DNS এবং HTTP-এর নাম শুনে থাকলেই চলবে। বিস্তারিত পরের অধ্যায়ে হবে।

## References
- [Linux man-pages](https://man7.org/linux/man-pages/)
- [GNU GDB Manual](https://sourceware.org/gdb/current/onlinedocs/gdb.html)
- [GCC Documentation](https://gcc.gnu.org/onlinedocs/)
- [The Linux Programming Interface](https://man7.org/tlpi/)
