

import tkinter as tk
from tkinter import ttk, messagebox


# --------------------------- TREE DATA STRUCTURE ---------------------------

class Node:
    """One node in the general Tree."""
    def __init__(self, name, node_type="menu", details="", parent=None):
        self.name = name
        self.node_type = node_type  # menu, info, question, result
        self.details = details
        self.parent = parent
        self.children = []

    def add_child(self, child):
        """Insert a child and set its parent pointer."""
        child.parent = self
        self.children.append(child)
        return child


def build_tree(data, parent=None):
    """
    Convert nested Python dictionaries into Tree nodes.
    Each item may have: name, type, details, children.
    """
    node = Node(
        name=data["name"],
        node_type=data.get("type", "menu"),
        details=data.get("details", ""),
        parent=parent,
    )
    for child_data in data.get("children", []):
        child = build_tree(child_data, node)
        node.children.append(child)
    return node


def preorder(node, depth=0):
    """Return all nodes in preorder (parent before children)."""
    output = [(depth, node)]
    for child in node.children:
        output.extend(preorder(child, depth + 1))
    return output


def find_nodes(node, search_text):
    """Find nodes whose names contain the search text."""
    found = []
    search_text = search_text.lower().strip()
    for _, current in preorder(node):
        if search_text in current.name.lower():
            found.append(current)
    return found


def full_path(node):
    """Return the path from the root to this node."""
    parts = []
    current = node
    while current is not None:
        parts.append(current.name)
        current = current.parent
    return "  >  ".join(reversed(parts))


# ------------------------------ TREE CONTENT ------------------------------
# Add, remove, or change experiments here. Each child can have more children.
#
# Types:
#   "menu"     = show selectable child options
#   "info"     = show information/details
#   "question" = ask a diagnostic question; choose a child answer
#   "result"   = final likely cause / recommendation
#
# A menu/question with children displays buttons for those children.
# An info/result node displays its details and any children it has.

EXPERIMENTS = [
    {
        "name": "Rectification",
        "type": "menu",
        "details": "Choose whether to plan a rectifier circuit or troubleshoot one.",
        "children": [
            {
                "name": "Create a Circuit",
                "type": "menu",
                "details": "Choose the rectifier type.",
                "children": [
                    {
                        "name": "Half-Wave Rectifier",
                        "type": "info",
                        "details": (
                            "Typical educational setup:\n"
                            "• AC source or suitably isolated low-voltage transformer\n"
                            "• 1 rectifier diode with suitable current and reverse-voltage ratings\n"
                            "• Load resistor (for example, 1 kΩ, 0.25 W or higher after checking power)\n"
                            "• Breadboard/trainer board and connecting leads\n\n"
                            "Connect the diode in series with the load. Observe the output across the load. "
                            "Confirm source voltage, diode ratings, and resistor power before building."
                        ),
                    },
                    {
                        "name": "Bridge Rectifier",
                        "type": "info",
                        "details": (
                            "Typical educational setup:\n"
                            "• 4 rectifier diodes or a bridge rectifier module\n"
                            "• Suitable isolated low-voltage AC source\n"
                            "• Load resistor selected for the expected voltage and power\n"
                            "• Connecting leads and a multimeter/oscilloscope\n\n"
                            "The four diodes form a bridge. The load connects to the DC output terminals. "
                            "Check the circuit diagram and polarity before powering it."
                        ),
                    },
                    {
                        "name": "Full-Wave Center-Tapped Rectifier",
                        "type": "info",
                        "details": (
                            "Typical educational setup:\n"
                            "• A center-tapped, isolated low-voltage transformer\n"
                            "• 2 rectifier diodes with suitable ratings\n"
                            "• Load resistor selected for expected voltage and power\n"
                            "• Connecting leads and measuring instruments\n\n"
                            "The center tap is the circuit reference for the load arrangement. "
                            "Verify transformer secondary ratings and diode orientation using your lab diagram."
                        ),
                    },
                ],
            },
            {
                "name": "Diagnose a Fault",
                "type": "menu",
                "details": "Choose the symptom that best matches the observed circuit behaviour.",
                "children": [
                    {
                        "name": "No output voltage",
                        "type": "question",
                        "details": "With power off before touching wiring, has the source setting and connection been verified?",
                        "children": [
                            {
                                "name": "No, source not verified",
                                "type": "result",
                                "details": (
                                    "Possible issue: source setup or connection.\n"
                                    "Recommendation: switch off before changing wiring. Check the trainer's "
                                    "approved source setting, output terminals, and leads. Ask the lab supervisor "
                                    "if the source or isolation arrangement is uncertain."
                                ),
                            },
                            {
                                "name": "Yes, source verified",
                                "type": "question",
                                "details": "With power off, have the diode orientation and wiring been checked against the circuit diagram?",
                                "children": [
                                    {
                                        "name": "No, wiring not checked",
                                        "type": "result",
                                        "details": (
                                            "Possible issue: incorrect diode orientation or wiring.\n"
                                            "Recommendation: disconnect power, compare each connection with "
                                            "the approved schematic, and verify diode polarity before testing again."
                                        ),
                                    },
                                    {
                                        "name": "Yes, wiring checked",
                                        "type": "result",
                                        "details": (
                                            "Possible issue: open component, poor connection, or measurement setup.\n"
                                            "Recommendation: with power disconnected, ask the instructor to help "
                                            "check continuity and component condition. Confirm the meter is set "
                                            "to the correct measurement mode."
                                        ),
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "name": "Output is lower than expected",
                        "type": "question",
                        "details": "Is the output being measured across the correct load terminals using the correct meter mode?",
                        "children": [
                            {
                                "name": "No, measurement uncertain",
                                "type": "result",
                                "details": (
                                    "Possible issue: measurement setup.\n"
                                    "Recommendation: check the lab diagram for the correct measurement points "
                                    "and meter mode. Ask the instructor before changing instrument connections."
                                ),
                            },
                            {
                                "name": "Yes, measurement is correct",
                                "type": "question",
                                "details": "Does the source match the voltage and frequency specified in the experiment?",
                                "children": [
                                    {
                                        "name": "No, source differs",
                                        "type": "result",
                                        "details": (
                                            "Possible issue: incorrect source settings.\n"
                                            "Recommendation: switch off the output and set it to the value "
                                            "specified in the lab instructions."
                                        ),
                                    },
                                    {
                                        "name": "Yes, source matches",
                                        "type": "result",
                                        "details": (
                                            "Possible causes include diode voltage drop, excessive loading, or a "
                                            "component/wiring problem.\n"
                                            "Recommendation: compare the measured waveform with the expected "
                                            "rectifier waveform and have the instructor verify load and component ratings."
                                        ),
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "name": "Output waveform is incorrect",
                        "type": "result",
                        "details": (
                            "Possible causes include diode orientation, incorrect bridge/center-tap wiring, "
                            "an unsuitable source, or incorrect oscilloscope settings.\n"
                            "Recommendation: power off before checking connections. Compare the wiring with the "
                            "approved schematic, then verify probe ground and measurement settings with the instructor."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "name": "DC Smoothing",
        "type": "menu",
        "details": "Explore a smoothing capacitor circuit or troubleshoot its output.",
        "children": [
            {
                "name": "Create a Circuit",
                "type": "info",
                "details": (
                    "Typical setup:\n"
                    "• Rectifier circuit or approved low-voltage rectified supply\n"
                    "• Electrolytic smoothing capacitor with suitable voltage rating and correct polarity\n"
                    "• Load resistor with adequate power rating\n"
                    "• Measuring instrument and connecting leads\n\n"
                    "The capacitor is placed across the DC load to reduce ripple. Discharge capacitors safely "
                    "using the lab procedure before handling. Never reverse the polarity of an electrolytic capacitor."
                ),
            },
            {
                "name": "Diagnose a Fault",
                "type": "menu",
                "details": "Select the symptom.",
                "children": [
                    {
                        "name": "Ripple is too high",
                        "type": "question",
                        "details": "Is the smoothing capacitor connected with the correct polarity and across the intended output?",
                        "children": [
                            {
                                "name": "No or unsure",
                                "type": "result",
                                "details": (
                                    "Possible issue: capacitor connection or polarity.\n"
                                    "Recommendation: disconnect power and follow the lab's capacitor-discharge procedure. "
                                    "Verify polarity and connection points against the schematic before reconnecting."
                                ),
                            },
                            {
                                "name": "Yes",
                                "type": "result",
                                "details": (
                                    "Possible causes include insufficient capacitance for the load, a heavy load, "
                                    "or a source/rectifier issue.\n"
                                    "Recommendation: compare ripple with the expected result and check capacitor, "
                                    "load, and source ratings with the lab instructor."
                                ),
                            },
                        ],
                    },
                    {
                        "name": "No DC output",
                        "type": "result",
                        "details": (
                            "Possible causes include no rectifier output, an open connection, or a measurement error.\n"
                            "Recommendation: power off before inspecting wiring. Check the rectifier stage and meter "
                            "settings according to the experiment sheet."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "name": "BJT Circuits",
        "type": "menu",
        "details": "Choose a BJT circuit task.",
        "children": [
            {
                "name": "Create a Circuit",
                "type": "menu",
                "details": "Choose the BJT configuration.",
                "children": [
                    {
                        "name": "Common-Emitter Amplifier",
                        "type": "info",
                        "details": (
                            "Typical setup:\n"
                            "• NPN BJT (use the exact part specified by your lab)\n"
                            "• Base-bias or voltage-divider bias resistors, selected from the lab design\n"
                            "• Collector resistor and emitter resistor as specified\n"
                            "• Coupling/bypass capacitors if required by the design\n"
                            "• Suitable low-voltage DC supply, signal generator, and oscilloscope\n\n"
                            "Resistor and capacitor values depend on the required operating point and gain. "
                            "Use your assigned circuit schematic rather than assuming universal values. "
                            "Check transistor pinout before wiring."
                        ),
                    },
                    {
                        "name": "Common-Collector (Emitter Follower)",
                        "type": "info",
                        "details": (
                            "Typical setup:\n"
                            "• BJT of the specified type\n"
                            "• Bias resistors selected for the required operating point\n"
                            "• Suitable emitter/load resistor\n"
                            "• Low-voltage DC supply and signal source\n"
                            "• Oscilloscope or multimeter\n\n"
                            "Use the lab schematic for component values and check the transistor pinout before wiring."
                        ),
                    },
                ],
            },
            {
                "name": "Diagnose a Fault",
                "type": "menu",
                "details": "Select the observed symptom.",
                "children": [
                    {
                        "name": "No amplified output",
                        "type": "question",
                        "details": "Has the transistor part number and pinout been verified against its datasheet?",
                        "children": [
                            {
                                "name": "No, pinout not verified",
                                "type": "result",
                                "details": (
                                    "Possible issue: incorrect transistor pin connections.\n"
                                    "Recommendation: turn off the supply and verify the exact transistor pinout "
                                    "using its datasheet and the lab schematic."
                                ),
                            },
                            {
                                "name": "Yes, pinout verified",
                                "type": "question",
                                "details": "Is the DC bias/operating point within the expected range from the lab design?",
                                "children": [
                                    {
                                        "name": "No, bias is incorrect",
                                        "type": "result",
                                        "details": (
                                            "Possible issue: bias resistor, supply, or connection problem.\n"
                                            "Recommendation: turn off power before checking wiring. Compare DC "
                                            "node voltages with the expected values in the lab sheet."
                                        ),
                                    },
                                    {
                                        "name": "Yes, bias is correct",
                                        "type": "result",
                                        "details": (
                                            "Possible causes include signal-generator settings, coupling capacitor "
                                            "connections, or measurement setup.\n"
                                            "Recommendation: verify the input signal and probe settings using the "
                                            "approved lab procedure."
                                        ),
                                    },
                                ],
                            },
                        ],
                    },
                    {
                        "name": "Output is distorted",
                        "type": "result",
                        "details": (
                            "Possible causes include incorrect bias, excessive input amplitude, loading, or unsuitable "
                            "measurement settings.\n"
                            "Recommendation: compare the operating point and input amplitude with the lab instructions."
                        ),
                    },
                ],
            },
        ],
    },
]


# ------------------------------ TKINTER GUI -------------------------------

class ElectricalFaultApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Electrical Fault Diagnosis and Recommendation System")
        self.root.geometry("900x650")
        self.root.minsize(720, 520)

        self.tree_root = build_tree({
            "name": "Electrical Experiments",
            "type": "menu",
            "details": "Choose an experiment to create a circuit or diagnose a fault.",
            "children": EXPERIMENTS,
        })
        self.current_node = self.tree_root
        self.history = []  # screens visited; supports Back even in a branched Tree

        self._setup_style()
        self._build_layout()
        self.show_node(self.tree_root, save_history=False)

    def _setup_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"))
        style.configure("Subtitle.TLabel", font=("Segoe UI", 10))
        style.configure("Option.TButton", font=("Segoe UI", 11), padding=10)
        style.configure("Nav.TButton", padding=7)

    def _build_layout(self):
        outer = ttk.Frame(self.root, padding=16)
        outer.pack(fill="both", expand=True)

        header = ttk.Frame(outer)
        header.pack(fill="x", pady=(0, 12))

        ttk.Label(
            header,
            text="Electrical Fault Diagnosis System",
            style="Title.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            header,
            text="Explore experiments • Build circuit guides • Diagnose common lab faults",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(4, 0))

        nav = ttk.Frame(outer)
        nav.pack(fill="x", pady=(0, 10))
        self.back_button = ttk.Button(
            nav, text="← Back", style="Nav.TButton", command=self.go_back
        )
        self.back_button.pack(side="left")
        ttk.Button(
            nav, text="⌂ Home", style="Nav.TButton", command=self.go_home
        ).pack(side="left", padx=(8, 0))
        ttk.Button(
            nav, text="View Tree", style="Nav.TButton", command=self.view_tree
        ).pack(side="left", padx=(8, 0))
        ttk.Button(
            nav, text="Search", style="Nav.TButton", command=self.search_dialog
        ).pack(side="left", padx=(8, 0))

        self.path_label = ttk.Label(outer, text="", foreground="#3567a8")
        self.path_label.pack(fill="x", pady=(0, 8))

        self.content = ttk.Frame(outer)
        self.content.pack(fill="both", expand=True)

        footer = ttk.Label(
            outer,
            text="Educational aid only. Follow your lab manual and instructor's safety rules.",
            style="Subtitle.TLabel"
        )
        footer.pack(fill="x", pady=(10, 0))

    def _clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_node(self, node, save_history=True):
        if save_history and self.current_node is not node:
            self.history.append(self.current_node)

        self.current_node = node
        self._clear_content()
        self.path_label.config(text="Path: " + full_path(node))
        self.back_button.config(state=("normal" if self.history else "disabled"))

        ttk.Label(
            self.content, text=node.name, style="Title.TLabel"
        ).pack(anchor="w", pady=(2, 8))

        if node.details:
            detail_box = ttk.LabelFrame(self.content, text="Information", padding=12)
            detail_box.pack(fill="x", pady=(0, 12))
            detail_label = ttk.Label(
                detail_box, text=node.details, justify="left", wraplength=810
            )
            detail_label.pack(anchor="w", fill="x")

        if node.children:
            ttk.Label(
                self.content,
                text="Choose an option:",
                font=("Segoe UI", 11, "bold")
            ).pack(anchor="w", pady=(0, 8))

            options_frame = ttk.Frame(self.content)
            options_frame.pack(fill="both", expand=True)

            for index, child in enumerate(node.children):
                button = ttk.Button(
                    options_frame,
                    text=child.name + "   ›",
                    style="Option.TButton",
                    command=lambda selected=child: self.show_node(selected),
                )
                button.pack(fill="x", pady=4, anchor="n")
        else:
            ttk.Label(
                self.content,
                text="End of this path. Use Back to return to the previous choice, or Home to start again.",
                wraplength=800
            ).pack(anchor="w", pady=8)

    def go_back(self):
        if self.history:
            previous = self.history.pop()
            self.show_node(previous, save_history=False)
            self.back_button.config(state=("normal" if self.history else "disabled"))

    def go_home(self):
        self.history.clear()
        self.show_node(self.tree_root, save_history=False)

    def view_tree(self):
        win = tk.Toplevel(self.root)
        win.title("Tree Structure")
        win.geometry("650x520")

        ttk.Label(win, text="Experiment Tree (Preorder Traversal)", style="Title.TLabel").pack(
            anchor="w", padx=12, pady=(12, 6)
        )
        text_box = tk.Text(win, wrap="none", font=("Consolas", 10))
        yscroll = ttk.Scrollbar(win, orient="vertical", command=text_box.yview)
        text_box.configure(yscrollcommand=yscroll.set)
        text_box.pack(side="left", fill="both", expand=True, padx=(12, 0), pady=12)
        yscroll.pack(side="right", fill="y", padx=(0, 12), pady=12)

        for depth, node in preorder(self.tree_root):
            text_box.insert("end", "    " * depth + "• " + node.name + "\n")
        text_box.config(state="disabled")

    def search_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Search Experiments and Faults")
        dialog.geometry("520x420")
        dialog.transient(self.root)

        ttk.Label(dialog, text="Enter an experiment, symptom, or fault name:").pack(
            anchor="w", padx=12, pady=(12, 6)
        )
        search_var = tk.StringVar()
        entry = ttk.Entry(dialog, textvariable=search_var)
        entry.pack(fill="x", padx=12)
        entry.focus_set()

        results = tk.Listbox(dialog, height=14)
        results.pack(fill="both", expand=True, padx=12, pady=10)

        matches = []

        def run_search():
            nonlocal matches
            results.delete(0, "end")
            matches = find_nodes(self.tree_root, search_var.get())
            for item in matches:
                results.insert("end", full_path(item))
            if not matches:
                results.insert("end", "No matching nodes found.")

        def open_selected(_event=None):
            selection = results.curselection()
            if selection and selection[0] < len(matches):
                selected_node = matches[selection[0]]
                dialog.destroy()
                self.show_node(selected_node)

        ttk.Button(dialog, text="Search", command=run_search).pack(pady=(0, 6))
        results.bind("<Double-Button-1>", open_selected)
        ttk.Button(dialog, text="Open Selected Result", command=open_selected).pack(pady=(0, 12))
        entry.bind("<Return>", lambda _event: run_search())


def main():
    root = tk.Tk()
    ElectricalFaultApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
