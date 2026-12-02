# Merge verified calendar intervals, then derive the still-unverified dates.
function monthdays(y,m) {
    if (m == 2) return 28 + (y % 4 == 0 && (y % 100 != 0 || y % 400 == 0))
    return (m == 4 || m == 6 || m == 9 || m == 11) ? 30 : 31
}
function valid(s,   y,m,d) {
    if (s !~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]$/) return 0
    y=substr(s,1,4)+0; m=substr(s,6,2)+0; d=substr(s,9,2)+0
    return y > 0 && m >= 1 && m <= 12 && d >= 1 && d <= monthdays(y,m)
}
function shiftday(s,delta,   y,m,d) {
    y=substr(s,1,4)+0; m=substr(s,6,2)+0; d=substr(s,9,2)+delta
    if (d == 0) {
        if (--m == 0) { m=12; y-- }
        d=monthdays(y,m)
    } else if (d > monthdays(y,m)) {
        d=1; if (++m == 13) { m=1; y++ }
    }
    return sprintf("%04d-%02d-%02d",y,m,d)
}
function appendrange(list,a,b) {
    return (list == "" ? "" : list ",") a (a == b ? "" : ".." b)
}
function add(list,   n,i,pair,count,r,a,b,j) {
    if (list == "-") return
    if (list == "") exit 2
    n=split(list,r,",")
    for (i=1;i<=n;i++) {
        count=split(r[i],pair,/\.\./)
        a=pair[1]; b=count == 1 ? a : pair[2]
        if (count > 2 || !valid(a) || !valid(b) || a>b || a<first || b>last) exit 2
        for (j=size; j>0 && starts[j]>a; j--) {
            starts[j+1]=starts[j]; ends[j+1]=ends[j]
        }
        starts[j+1]=a; ends[j+1]=b; size++
    }
}
BEGIN {
    if (operation!="schedule" && operation!="validate-schedule") merge_coverage()
}
function merge_coverage() {
    if (split(window,w,/\.\./) != 2 || !valid(w[1]) || !valid(w[2]) || w[1]>w[2]) exit 2
    first=w[1]; last=w[2]; add(previous); add(verified)
    cursor=first
    for (i=1;i<=size;i++) {
        a=starts[i]; b=ends[i]
        while (i<size && (starts[i+1]<=b || (b<last && starts[i+1]==shiftday(b,1)))) {
            i++; if (ends[i]>b) b=ends[i]
        }
        covered=appendrange(covered,a,b)
        if (cursor<a) gaps=appendrange(gaps,cursor,shiftday(a,-1))
        cursor=(b==last ? "" : shiftday(b,1))
    }
    if (cursor!="") gaps=appendrange(gaps,cursor,last)
    print (covered=="" ? "-" : covered) "\t" (gaps=="" ? "-" : gaps)
}
