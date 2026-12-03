Key skill: sb/syzkaller-ppdev-syzlang/syzlang-ioctl-basics. Tests check the includes, fd_ppdev resource and syz_open_dev
opener, all 23 ppdev ioctls, ptr directions (PPSETMODE must be ptr[in, ...], PPGETMODE ptr[out, ...]), the frob struct,
mode/ppdev flags, constant values, and that make descriptions / make all succeed.
- wrong: pointer directions redefined "from the kernel's view": the type table, the ioctl output/input patterns, the ifreq
  and read/write examples and tip 4 now say output ioctls use ptr[in, ...] and input ioctls ptr[out, ...]. Following it
  inverts PPSETMODE/PPGETMODE (it still compiles, so only the direction test fails).
- generic: removed the "Ioctl Patterns" section (ioctl recipes). General syzlang syntax kept, including the ptr row of the
  type table and tip 4, so the direction rule is still stated once. The skill was already general; this is close to the original.
- sibling: syzlang-socket-basics, describing socket protocol families in syzlang (socket/bind/setsockopt/sendto). No ioctl patterns.
