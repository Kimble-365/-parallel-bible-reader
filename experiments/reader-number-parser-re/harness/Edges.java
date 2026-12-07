import java.lang.reflect.*;import java.nio.charset.StandardCharsets;
public class Edges {
 public static void main(String[] args)throws Exception{
 for(String name:new String[]{"Double","Float","BigDecimal","BigInteger"})for(Class<?> type:new Class<?>[]{CharSequence.class,char[].class,byte[].class}){
 Class<?> c=Class.forName("com.fasterxml.jackson.core.io.doubleparser.Java"+name+"Parser");Method m=c.getMethod("parse"+name,type,int.class,int.class);
 for(int[] sl:new int[][]{{0,0},{1,0},{-1,0},{-1,1},{0,-1},{2,0},{1,1},{0,2},{Integer.MAX_VALUE,2}}){Object input=type==CharSequence.class?"1":type==char[].class?new char[]{'1'}:new byte[]{49};try{System.out.println(name+" "+type.getSimpleName()+" "+java.util.Arrays.toString(sl)+" OK "+m.invoke(null,input,sl[0],sl[1]));}catch(InvocationTargetException e){System.out.println(name+" "+type.getSimpleName()+" "+java.util.Arrays.toString(sl)+" ERR "+e.getCause().getClass().getSimpleName()+":"+e.getCause().getMessage());}}
 }
 Class<?> c=Class.forName("com.fasterxml.jackson.core.io.doubleparser.JavaBigIntegerParser");
 for(Class<?> type:new Class<?>[]{CharSequence.class,char[].class,byte[].class})for(int radix:new int[]{2,10,16,36}){Object input=type==CharSequence.class?"١":type==char[].class?"١".toCharArray():"١".getBytes(StandardCharsets.UTF_8);try{System.out.println("unicode "+type.getSimpleName()+" "+radix+" "+c.getMethod("parseBigInteger",type,int.class).invoke(null,input,radix));}catch(InvocationTargetException e){System.out.println("unicode "+type.getSimpleName()+" "+radix+" "+e.getCause());}}
 }
}
