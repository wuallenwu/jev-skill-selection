---
name: syzlang-socket-basics
description: Syzkaller syzlang patterns for describing socket syscalls (socket, bind, connect, setsockopt, sendmsg) for new protocol families
---

# Syzlang Socket Basics

Describe a new socket protocol family for syzkaller fuzzing. Socket descriptions live in
`/opt/syzkaller/sys/linux/socket_*.txt`, one file per family.

## Socket Resource

Each family gets its own fd resource derived from `sock`:
```
resource sock_myproto[sock]
```

## Creating the Socket

```
socket$myproto(domain const[AF_MYPROTO], type const[SOCK_DGRAM], proto const[0]) sock_myproto
socketpair$myproto(domain const[AF_MYPROTO], type const[SOCK_DGRAM], proto const[0], fds ptr[out, myproto_pair])

myproto_pair {
	fd0	sock_myproto
	fd1	sock_myproto
}
```

## Addresses

```
sockaddr_myproto {
	family	const[AF_MYPROTO, int16]
	port	int16be
	addr	array[int8, 4]
}

bind$myproto(fd sock_myproto, addr ptr[in, sockaddr_myproto], addrlen len[addr])
connect$myproto(fd sock_myproto, addr ptr[in, sockaddr_myproto], addrlen len[addr])
```

## Socket Options

Group option names into a flag set and describe each value type:
```
myproto_opts = MYPROTO_OPT_A, MYPROTO_OPT_B

setsockopt$myproto_int(fd sock_myproto, level const[SOL_MYPROTO], opt flags[myproto_opts], val ptr[in, int32], len len[val])
```

## Sending Data

```
sendto$myproto(fd sock_myproto, buf buffer[in], len len[buf], f flags[send_flags], addr ptr[in, sockaddr_myproto], addrlen len[addr])
```

`send_flags` and `msghdr` helpers are already defined in `socket.txt`; reuse them instead of redefining.

## Constants

After adding a family, run `make extract TARGETOS=linux SOURCEDIR=<kernel>` to generate the `.const` file, then
`make descriptions`.

## Tips

1. Copy an existing family file such as `socket_netlink.txt` as a template
2. Use `int16be`/`int32be` for network-byte-order fields
3. Keep one `socket$` variant per (domain, type) pair the kernel accepts
