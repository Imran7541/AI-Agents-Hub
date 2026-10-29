// Decompiles all functions in a binary and exports to a readable C file.
// Package: Ghidra Headless Script
// Repository: https://github.com/nationalsecurityagency/ghidra

import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.File;
import java.io.PrintWriter;

public class ExportDecompiledC extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        String outputFile = (args.length > 0) ? args[0] : (currentProgram.getName() + ".decompiled.c");

        DecompInterface decomp = new DecompInterface();
        decomp.openProgram(currentProgram);

        File out = new File(outputFile);
        try (PrintWriter writer = new PrintWriter(out)) {
            writer.println("// ==========================================================================");
            writer.println("// Decompiled with NSA Ghidra Headless Decompiler");
            writer.println("// Source Binary : " + currentProgram.getName());
            writer.println("// Target Format : " + currentProgram.getExecutableFormat());
            writer.println("// Architecture  : " + currentProgram.getLanguage().getLanguageDescription().getDescription());
            writer.println("// Compiler Spec : " + currentProgram.getCompilerSpec().getCompilerSpecID());
            writer.println("// ==========================================================================\n");

            FunctionIterator iter = currentProgram.getFunctionManager().getFunctions(true);
            int total = 0;
            int successful = 0;

            while (iter.hasNext() && !monitor.isCancelled()) {
                Function f = iter.next();
                total++;
                writer.println("// --------------------------------------------------------------------------");
                writer.println("// Procedure : " + f.getName());
                writer.println("// Address   : " + f.getEntryPoint());
                writer.println("// Signature : " + f.getPrototypeString(true, false));
                writer.println("// --------------------------------------------------------------------------");

                DecompileResults results = decomp.decompileFunction(f, 30, monitor);
                if (results != null && results.decompileCompleted() && results.getDecompiledFunction() != null) {
                    writer.println(results.getDecompiledFunction().getC());
                    successful++;
                } else {
                    writer.println("// [Warning: Decompilation incomplete or failed for " + f.getName() + "]");
                }
                writer.println();
            }

            writer.println("// ==========================================================================");
            writer.println("// Summary: Decompiled " + successful + "/" + total + " procedures successfully.");
            writer.println("// ==========================================================================");
        }

        println("NSA Ghidra: Successfully exported " + currentProgram.getName() + " to " + out.getAbsolutePath());
    }
}
