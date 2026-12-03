# অধ্যায় ১: Foundations
## কম্পিউটারের ভেতরের জগৎ বুঝে Security শেখার ভিত্তি

একটি Program চালালে আমরা সাধারণত তার Input দিই, Output দেখি, তারপর পরের কাজে চলে যাই। কিন্তু Security Engineer-এর কাজের জন্য এই দৃশ্যমান অংশটুকু যথেষ্ট নয়। Program যখন চলে, তখন CPU কোন Instruction চালায়? Variable কোথায় থাকে? Function শেষ হলে তার Local Variable-এর কী হয়? Operating System কীভাবে একটি Program-কে অন্য Program থেকে আলাদা রাখে?

এই প্রশ্নগুলোর উত্তরই হলো Low-level Security শেখার ভিত্তি। এখানে আমরা কম্পিউটারকে শুধু ব্যবহার করব না, তার ভেতরের কাজের ধরনও পর্যবেক্ষণ করব।

## শেখার লক্ষ্য

এই অধ্যায় শেষে তুমি:

- Source Code থেকে Executable তৈরি হওয়ার ধাপ ব্যাখ্যা করতে পারবে।
- Variable, Address, Pointer, Array ও Struct-এর সম্পর্ক বুঝবে।
- Stack, Heap, Global Data ও Code Segment-এর ধারণা ব্যাখ্যা করতে পারবে।
- Process, Thread, File Descriptor এবং System Call আলাদা করতে পারবে।
- Linux Terminal দিয়ে Process ও File সম্পর্কে প্রাথমিক তথ্য সংগ্রহ করতে পারবে।
- CPU Register, Instruction ও Memory Address-এর ভূমিকা বুঝবে।

## ১. একটি Program আসলে কীভাবে চলে?

ধরা যাক, তুমি C-তে লিখলে:

```c
#include <stdio.h>

int main(void) {
    int answer = 42;
    printf("%d\\n", answer);
    return 0;
}
```

তুমি Source Code লিখেছ, কিন্তু CPU সরাসরি এই C ভাষা বোঝে না। CPU বোঝে তার Instruction Set Architecture (ISA)-এর Machine Instructions। তাই Source Code-কে কয়েকটি ধাপ পেরিয়ে Executable-এ রূপান্তর করতে হয়।

```mermaid
flowchart TD
    A["C Source Code (.c)"] --> B["Preprocessor"]
    B --> C["Compiler"]
    C --> D["Assembly Code"]
    D --> E["Assembler"]
    E --> F["Object File (.o)"]
    F --> G["Linker"]
    H["Libraries"] --> G
    G --> I["Executable"]
    I --> J["Operating System Loader"]
    J --> K["Running Process"]
```

**Preprocessor:** `#include`, `#define`-এর মতো Directive সামলায়। Header File-এর প্রয়োজনীয় Declaration যুক্ত করে।

**Compiler:** C-এর Syntax ও Type পরীক্ষা করে এবং Source Code-কে নিম্নস্তরের Representation-এ অনুবাদ করে। Compiler Optimization-ও করতে পারে।

**Assembler:** Assembly Instruction-কে Object File-এর Machine Code-এ রূপান্তর করে।

**Linker:** এক বা একাধিক Object File এবং প্রয়োজনীয় Library-এর Symbol মিলিয়ে Executable তৈরি করে। কোনো Function-এর Implementation অন্য Object File বা Library-তে থাকলে Linker তার সঙ্গে সংযোগ তৈরি করে।

**Loader:** Program চালু করার সময় Operating System Executable-এর প্রয়োজনীয় অংশ Memory-তে Map করে, Runtime Environment প্রস্তুত করে এবং Program-এর Entry Point-এ নিয়ন্ত্রণ হস্তান্তর করে।

একটি গুরুত্বপূর্ণ পার্থক্য মনে রাখো: **Compilation শেষ হওয়া আর Program চলা এক ঘটনা নয়।** Compilation Executable তৈরি করে; Execution-এর সময় Operating System সেটিকে Process হিসেবে চালায়।

### নিজে পরীক্ষা করো

```bash
gcc -E demo.c -o demo.i       # Preprocessor-এর Output
gcc -S demo.c -o demo.s       # Assembly Output
gcc -c demo.c -o demo.o      # Object File
gcc demo.o -o demo            # Link করে Executable
file demo
```

প্রতিটি Command চালিয়ে Output দেখো। `demo.i`, `demo.s` এবং `demo.o` একই ধরনের File নয়। তাদের পার্থক্য বোঝার চেষ্টা করো।

## ২. Variable, Address ও Pointer

একটি Variable হলো Program-এ কোনো Value বোঝানোর নাম। Program চলার সময় Variable-এর Value কোথাও সংরক্ষিত থাকে। অনেক ক্ষেত্রে সেই Storage-এর একটি Memory Address থাকে।

```c
int age = 32;
int *age_ptr = &age;

printf("value = %d\\n", age);
printf("address = %p\\n", (void *)&age);
printf("through pointer = %d\\n", *age_ptr);
```

এখানে তিনটি বিষয় আলাদা:

- `age` হলো Variable-এর নাম; এর Value হলো `32`।
- `&age` হলো `age`-এর Address।
- `age_ptr` হলো Pointer Variable, যার মধ্যে `age`-এর Address রাখা হয়েছে।
- `*age_ptr` দিয়ে সেই Address-এ থাকা Value Access করা হয়।

`&`-কে এখানে Address-of Operator এবং `*`-কে Pointer Dereference Operator হিসেবে পড়বে।

```mermaid
flowchart LR
    A["age_ptr"] -->|"contains address"| B["Memory location: age"]
    B --> C["Stored value: 32"]
```

Pointer মানেই বিপজ্জনক কিছু নয়। এটি C-তে Data Structure, Function Parameter, Dynamic Memory এবং System Interface তৈরির মৌলিক উপকরণ। বিপদ তৈরি হয় যখন Pointer ভুল Address নির্দেশ করে, কোনো Object-এর Lifetime শেষ হওয়ার পরও ব্যবহার করা হয়, অথবা অনুমোদিত Memory Boundary ছাড়িয়ে যায়।

### Array ও Pointer

Array-তে একই Type-এর একাধিক Element ধারাবাহিকভাবে রাখা হয়। C-তে অনেক Expression-এ Array-এর নাম প্রথম Element-এর Pointer-এ রূপ নেয়, তবে Array এবং Pointer এক জিনিস নয়। `sizeof(array)` এবং `sizeof(pointer)`-এর ফল সাধারণত আলাদা।

```c
int scores[] = {70, 80, 90};
int *p = scores;

printf("%d\\n", scores[1]); // 80
printf("%d\\n", *(p + 1)); // 80
printf("%zu\\n", sizeof(scores));
printf("%zu\\n", sizeof(p));
```

Pointer Arithmetic Type-এর Size অনুযায়ী এগোয়। `p + 1` মানে এক Byte সামনে যাওয়া নয়; পরবর্তী `int` Element-এর অবস্থানে যাওয়া।

## ৩. C-এর কয়েকটি অপরিহার্য ধারণা

Pointer শেখার আগে C-এর Data Type ও Data Representation পরিষ্কার থাকা দরকার। Type শুধু কোন ধরনের Value রাখা হবে তা বলে না; কত Byte Memory লাগবে এবং কোন Operation বৈধ, সেটিও প্রভাবিত করে।

### Integer Type ও Signed/Unsigned

C-তে `char`, `short`, `int`, `long` এবং `long long`-এর মতো Integer Type আছে। প্রতিটি Type-এর Size Platform ও Implementation অনুযায়ী বদলাতে পারে। নির্দিষ্ট Width দরকার হলে `stdint.h`-এর `int32_t`, `uint64_t`-এর মতো Type ব্যবহার করা যায়, যদি Implementation সেটি সমর্থন করে।

- **Signed Integer:** ধনাত্মক ও ঋণাত্মক মান প্রকাশ করতে পারে।
- **Unsigned Integer:** শূন্য ও ধনাত্মক মান প্রকাশ করে।
- **Overflow:** কোনো Type-এর প্রকাশযোগ্য সীমা ছাড়িয়ে গেলে আচরণ Type অনুযায়ী আলাদা হয়। Unsigned Arithmetic modulo নিয়মে Wrap করে; Signed Overflow C-তে Undefined Behavior।

```c
#include <stdint.h>
#include <stdio.h>
#include <limits.h>

int main(void) {
    int score = 90;
    unsigned int count = 3;
    uint32_t identifier = 1000;

    printf("score = %d\\n", score);
    printf("count = %u\\n", count);
    printf("identifier = %" PRIu32 "\\n", identifier);
    printf("INT_MAX = %d\\n", INT_MAX);
    return 0;
}
```

Format Specifier-ও Type-এর সঙ্গে মিলতে হবে। ভুল Format Specifier দিলে Undefined Behavior হতে পারে। `printf`-এ `%d` সাধারণত `int`, `%u` `unsigned int`, `%zu` `size_t` এবং `%p` Pointer-এর জন্য ব্যবহৃত হয়।

### C String আসলে কী?

C-তে আলাদা Built-in String Type নেই। সাধারণ String হলো `char` Array, যার শেষে Null Terminator (`'\\0'`) থাকে।

```c
char name[] = "Rafi";
```

Memory-তে এটি পাঁচটি Byte-এর Character Sequence হতে পারে: `R`, `a`, `f`, `i`, `\\0`। তাই চারটি Letter-এর জন্যও পাঁচ Byte দরকার।

String নিয়ে কাজ করার সময় Buffer Capacity এবং Terminator-এর জায়গা হিসাব করতে হয়। `strlen(name)` Terminator বাদ দিয়ে Character Count দেয়; `sizeof(name)` Array-এর মোট Byte Size দেয়, যদি এটি ঐ Scope-এ প্রকৃত Array হয়।

### Struct

`struct` দিয়ে সম্পর্কিত একাধিক Field-কে একটি Object-এর মধ্যে রাখা যায়।

```c
struct User {
    int id;
    char name[32];
};

struct User user = {
    .id = 7,
    .name = "Rafi"
};
```

Compiler Struct-এর Field-এর মাঝে Alignment-এর জন্য Padding Byte যোগ করতে পারে। তাই `sizeof(struct User)` সবসময় Field-গুলোর Size-এর সরল যোগফল নাও হতে পারে।

### Function ও Error Handling

Function Program-কে ছোট, পুনর্ব্যবহারযোগ্য অংশে ভাগ করে। C-তে Function-এর Parameter ও Return Type স্পষ্টভাবে Declare করা হয়।

```c
#include <stdio.h>

int divide(int numerator, int denominator, int *result) {
    if (denominator == 0 || result == NULL) {
        return -1;
    }

    *result = numerator / denominator;
    return 0;
}
```

এখানে Function Return Code দিয়ে Success বা Failure জানায় এবং Pointer Parameter দিয়ে Result লিখে দেয়। C-তে Error Handling-এর একটি প্রচলিত পদ্ধতি হলো Return Value যাচাই করা। Library Function-এর Documentation পড়ে জানতে হবে কোন Error কীভাবে জানানো হয়।

## ৪. Process-এর Memory Layout

Operating System যখন একটি Program চালায়, তখন সেটিকে একটি Process হিসেবে পরিচালনা করে। Process-এর নিজস্ব Virtual Address Space থাকে। এটি Physical RAM-এর সরাসরি মানচিত্র নয়; CPU-র Memory Management Unit (MMU) এবং Operating System-এর Page Table Virtual Address-কে Physical Memory-র সঙ্গে Map করতে সাহায্য করে।

একটি সাধারণ Process-এর Address Space-এ ধারণাগতভাবে কয়েকটি অংশ থাকে:

```mermaid
flowchart TB
    H["উচ্চ Virtual Address"]
    S["Stack: Function call ও Local state"]
    M["Memory-mapped region: Shared library, mapped file"]
    HE["Heap: Dynamic allocation"]
    D["Data/BSS: Global ও static data"]
    T["Text: Program instructions"]
    L["নিম্ন Virtual Address"]
    H --- S --- M --- HE --- D --- T --- L
```

এটি বোঝার সুবিধার জন্য আঁকা একটি ধারণাগত চিত্র। বাস্তব Layout Architecture, Operating System, Compiler, ASLR এবং Process-এর অবস্থা অনুযায়ী বদলায়। Stack সবসময় একই দিকে বাড়বে বা Heap সবসময় Stack-এর দিকে বাড়বে, এমন ধরে নেওয়া যাবে না।

**Text/Code:** Program-এর Instruction থাকে।

**Data ও BSS:** Initialized এবং zero-initialized Global/Static Object-এর Storage থাকে।

**Heap:** Runtime-এ প্রয়োজনমতো Memory নেওয়ার জায়গা। C-তে `malloc`, `calloc`, `realloc` এবং `free` দিয়ে এর সঙ্গে কাজ করা হয়।

**Stack:** Function Call-এর সময় প্রয়োজনীয় Call State ও অনেক Local Object রাখার প্রচলিত জায়গা। Compiler সব Local Variable-কে Stack-এ রাখবেই, এমন নয়; Register-এও রাখতে পারে।

### Stack ও Heap-এর পার্থক্য

| বিষয় | Stack | Heap |
|---|---|---|
| সাধারণ ব্যবহার | Function Call ও Local State | Runtime Dynamic Allocation |
| ব্যবস্থাপনা | Calling Convention ও Runtime | Allocator এবং Program |
| Lifetime | সাধারণত Function/Block-এর সঙ্গে সম্পর্কিত | Explicitly Free বা অন্যভাবে Managed না হওয়া পর্যন্ত |
| সাধারণ ভুল | Stack Overflow, Invalid Lifetime | Leak, Double Free, Use-after-free |

Stack-কে “দ্রুত” আর Heap-কে “ধীর” বলে মুখস্থ করার বদলে তাদের Allocation ও Lifetime-এর পার্থক্য বোঝো। বাস্তব Performance Allocator, Access Pattern এবং Compiler-এর ওপর নির্ভর করে।

## ৫. Function Call-এর সময় কী ঘটে?

একটি Function Call মানে শুধু অন্য লাইনে চলে যাওয়া নয়। CPU-কে আগের কাজের অবস্থা মনে রাখতে হয়, নতুন Function-এর কাজ শুরু করতে হয় এবং শেষে আগের জায়গায় ফিরতে হয়।

এই কাজের নিয়মকে Calling Convention প্রভাবিত করে। কোন Argument কোন Register-এ যাবে, কোন Register সংরক্ষণ করতে হবে, Return Value কোথায় থাকবে, Stack কীভাবে ব্যবহৃত হবে, এসবের নিয়ম Architecture ও ABI অনুযায়ী নির্ধারিত হয়।

```mermaid
sequenceDiagram
    participant Caller
    participant CPU
    participant Callee as Called Function
    Caller->>CPU: Function call
    CPU->>Callee: Control transfers; return location preserved
    Note over Callee: Function executes using its call state
    Callee->>CPU: Return value and return
    CPU->>Caller: Continue after call
```

**Register** হলো CPU-র ভেতরের অতি দ্রুত ছোট Storage। উদাহরণ হিসেবে Instruction Pointer (IP/RIP) পরবর্তী Instruction-এর অবস্থান নির্দেশ করে; Stack Pointer (SP/RSP) Stack-এর বর্তমান অবস্থান ধরে রাখতে ব্যবহৃত হয়। নির্দিষ্ট Register-এর নাম Architecture অনুযায়ী বদলায়।

## ৬. Operating System ও Kernel

Operating System হলো Program ও Hardware-এর মাঝখানের ব্যবস্থাপনা স্তর। এটি Process Scheduling, Memory Management, File System, Device এবং Permission নিয়ন্ত্রণ করে।

Kernel হলো Operating System-এর মূল অংশ। সাধারণ Application সাধারণত সরাসরি Hardware নিয়ন্ত্রণ করে না; Kernel-এর নির্ধারিত Interface ব্যবহার করে।

### User Mode বনাম Kernel Mode

CPU-তে Privilege Level থাকে। সাধারণ Application সীমিত Privilege-এ চলে, যাকে User Mode বলা হয়। Kernel অধিক Privileged Mode-এ চলে। এই বিভাজন একটি Application-এর ভুল বা ক্ষতিকর কাজকে পুরো System-এর ওপর সরাসরি নিয়ন্ত্রণ পাওয়া থেকে সীমিত করতে সাহায্য করে।

```mermaid
flowchart TD
    A["User Application"] --> B["Library / Runtime"]
    B --> C["System Call Interface"]
    C --> D["Kernel"]
    D --> E["Hardware / Device"]
    E --> D
    D --> C
    C --> B
    B --> A
```

**System Call** হলো Kernel-এর সেবা চাওয়ার নিয়ন্ত্রিত উপায়। File Open, Process Create, Network Socket এবং Memory Mapping-এর মতো কাজের জন্য Program System Call ব্যবহার করতে পারে। C Library-র কোনো Function সবসময় সরাসরি একটি System Call নয়; অনেক সময় সেটি System Call-এর Wrapper বা আরও উচ্চস্তরের সুবিধা।

## ৭. Process, Thread ও File Descriptor

**Process** হলো চলমান Program-এর Execution Context এবং তার Resource-এর সমষ্টি। প্রতিটি Process-এর আলাদা Virtual Address Space থাকে।

**Thread** হলো Process-এর ভেতরে Execution-এর একটি ধারাবাহিকতা। একই Process-এর Thread-গুলো সাধারণত Address Space ও Process Resource ভাগ করে, কিন্তু প্রত্যেক Thread-এর নিজস্ব Stack ও Register State থাকে।

```mermaid
flowchart TB
    P["Process"]
    P --> M["Shared: Address Space, Open Files"]
    P --> T1["Thread 1"]
    P --> T2["Thread 2"]
    P --> T3["Thread 3"]
    T1 --> S1["Own Stack + Registers"]
    T2 --> S2["Own Stack + Registers"]
    T3 --> S3["Own Stack + Registers"]
```

একই Memory ভাগ করার সুবিধা আছে, ঝুঁকিও আছে। দুই Thread একই Data একসঙ্গে পরিবর্তন করলে Race Condition হতে পারে। Synchronization দরকার হয়।

**File Descriptor (FD)** হলো Process-এর কাছে Open Resource চেনার একটি ছোট Integer Handle। Linux-এ সাধারণত `0` হলো Standard Input, `1` Standard Output এবং `2` Standard Error। File ছাড়াও Socket ও Pipe-এর মতো Resource File Descriptor দিয়ে ব্যবহার করা যায়।

## ৮. Linux Terminal দিয়ে System পর্যবেক্ষণ

প্রথমে এই Command-গুলো নিজে চালাও:

| Command | কী দেখায় |
|---|---|
| `pwd` | বর্তমান Directory |
| `ls -la` | File ও Permission |
| `id` | User ও Group পরিচয় |
| `ps aux` | চলমান Process-এর Snapshot |
| `top` | Process ও Resource-এর Live View |
| `ss -lntup` | Listening Network Socket |
| `file ./program` | File-এর ধরন |
| `readelf -h ./program` | ELF Header |
| `strings ./program` | Binary-তে থাকা Printable String |
| `man 2 open` | System Call-এর Manual |

Command-এর Output অন্ধভাবে বিশ্বাস করবে না। উদাহরণস্বরূপ, `strings` কোনো Binary-র সব String বা Program-এর সম্পূর্ণ আচরণ দেখায় না। এটি কেবল Printable String খুঁজে দেয়।

## Hands-on Lab

### Lab A: Address ও Pointer পর্যবেক্ষণ

একটি C Program লিখে Integer, Array এবং Pointer-এর Address Print করো। Pointer Dereference করে Value পড়ো। প্রতিটি Output-এর পাশে নিজের ভাষায় ব্যাখ্যা লিখো।

### Lab B: Debugger দিয়ে Function Call দেখা

```bash
gcc -Wall -Wextra -g -O0 demo.c -o demo
gdb ./demo
```

GDB-তে:

```gdb
break main
run
next
step
print variable_name
print &variable_name
bt
info registers
```

- `next` বর্তমান Function-এর ভেতরে না ঢুকে পরের Source Line-এ যায়।
- `step` Function Call-এর ভেতরে ঢুকতে পারে।
- `bt` Call Stack দেখায়।
- `info registers` Register-এর অবস্থা দেখায়।

### Lab C: Process পর্যবেক্ষণ

একটি Terminal-এ `sleep 300` চালাও। অন্য Terminal-এ `ps`, `top` এবং `/proc/<PID>/status` দেখে Process সম্পর্কে তথ্য সংগ্রহ করো। শেষে `kill` দিয়ে নিজের তৈরি Process বন্ধ করো।

## Mini Project: Process Inspector

একটি ছোট Linux Utility তৈরি করো, যা ব্যবহারকারীর দেওয়া PID-এর জন্য উপলভ্য তথ্য দেখাবে:

- Process Name
- State
- Parent PID
- Command Line
- UID

Linux-এর `/proc/<pid>/` Interface থেকে তথ্য পড়তে পারো। File না পাওয়া, Permission না থাকা এবং Process মাঝপথে শেষ হয়ে যাওয়ার মতো Error Handle করবে। অন্য Process-এর Memory পড়া বা পরিবর্তন করা এই Project-এর অংশ নয়।

## সাধারণ ভুল ধারণা

1. **“একটি Variable মানেই Stack-এ থাকে।”** না। Storage Location Compiler ও Context অনুযায়ী বদলাতে পারে।
2. **“Pointer-এর মধ্যে Value থাকে।”** Pointer-এর মধ্যে Address থাকে; Dereference করলে সেই Address-এর Object পাওয়া যায়।
3. **“Process আর Program একই।”** Program হলো সংরক্ষিত Instructions; Process হলো চলমান Execution Instance।
4. **“System Call মানেই C Function।”** C Function System Call-এর Wrapper হতে পারে, কিন্তু দুটো ধারণা এক নয়।
5. **“Virtual Address মানেই RAM-এর Address।”** Virtual Address Process-এর Address Space-এর অংশ; Mapping-এর মাধ্যমে Physical Memory-তে পৌঁছায়।

## নিজেকে যাচাই করো

1. Compiler, Assembler ও Linker-এর কাজ আলাদা কীভাবে?
2. `&x`, `p` এবং `*p` কী বোঝায়?
3. Stack ও Heap-এর Lifetime কীভাবে আলাদা?
4. Process-এর Thread-গুলো কোন Resource ভাগ করে, কোন State আলাদা রাখে?
5. User Mode থেকে Kernel Service নিতে System Call কেন প্রয়োজন?
6. Virtual Address Space কেন Process Isolation-এ সাহায্য করে?

## পরবর্তী অধ্যায়ের প্রস্তুতি

পরের অধ্যায়ে Networking শিখব। এখানে শেখা Process, File Descriptor ও System Call-এর ধারণা কাজে লাগবে, কারণ Network Socket-ও Application-এর কাছে একটি Interface এবং Linux-এ Socket-কে File Descriptor দিয়ে ব্যবহার করা যায়।

## References

- [GCC Documentation](https://gcc.gnu.org/onlinedocs/)
- [GNU GDB Manual](https://sourceware.org/gdb/current/onlinedocs/gdb.html)
- [Linux man-pages](https://man7.org/linux/man-pages/)
- [The Linux Programming Interface](https://man7.org/tlpi/)
- [Linux Kernel Documentation](https://docs.kernel.org/)
