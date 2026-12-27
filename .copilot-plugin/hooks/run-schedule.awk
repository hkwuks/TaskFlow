# Generate closed calendar windows for an approved schedule.
function weekday(date,   y,m,d,offset) {
    split("0 3 2 5 0 3 5 1 4 6 2 4",offset," ")
    y=substr(date,1,4)+0; m=substr(date,6,2)+0; d=substr(date,9,2)+0
    if (m<3) y--
    return (y+int(y/4)-int(y/100)+int(y/400)+offset[m]+d)%7
}
function boundary(date,   day,i,y,m) {
    if (frequency=="weekly") {
        day=weekday(date)
        for (i=day; i>0 && i<week_last; i++) date=shiftday(date,1)
        return date
    }
    y=substr(date,1,4)+0; m=substr(date,6,2)+0
    return sprintf("%04d-%02d-%02d",y,m,monthdays(y,m))
}
function validtime(time) {
    return time ~ /^[0-9][0-9]:[0-9][0-9]$/ && substr(time,1,2)+0 < 24 && substr(time,4,2)+0 < 60
}
BEGIN {
    if (!valid(from) || !valid(until) || from>until || !validtime(close_time) ||
        (frequency!="weekly" && frequency!="monthly") ||
        (week_end!="" && (frequency!="weekly" || (week_end!="friday" && week_end!="sunday")))) exit 2
    week_last=(week_end=="friday" ? 5 : 7)
    if (operation=="validate-schedule") exit 0
    if (length(asof)!=16 || substr(asof,11,1)!="T") exit 2
    today=substr(asof,1,10); time=substr(asof,12)
    if (!valid(today) || !validtime(time)) exit 2
    for (start=from; start<=until && start<=today; start=shiftday(end,1)) {
        if (week_last==5) {
            while (valid(start) && (weekday(start)==0 || weekday(start)==6)) start=shiftday(start,1)
            if (start>until || start>today || !valid(start)) break
        }
        end=boundary(start)
        if (end>until) end=until
        if (end>today || (end==today && time<close_time)) break
        print start ".." end
        if (end==until) break
    }
}
