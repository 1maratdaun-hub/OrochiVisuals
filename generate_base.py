import os, base64, zlib

def write_file(path, content):
    dir_name = os.path.dirname(path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print("[+] Создан:", path)

write_file("gradle.properties", "org.gradle.jvmargs=-Xmx2G\nminecraft_version=1.21.4\nyarn_mappings=1.21.4+build.8\nloader_version=0.17.2\nfabric_version=0.114.0+1.21.4\nmod_version=1.0.0\nmaven_group=com.orochi.visuals\narchives_base_name=orochi-visuals")

write_file("build.gradle", "plugins {\n    id 'fabric-loom' version '1.9-SNAPSHOT'\n    id 'maven-publish'\n}\nversion = project.mod_version\ngroup = project.maven_group\nrepositories {\n    mavenCentral()\n}\ndependencies {\n    minecraft \"com.mojang:minecraft:${project.minecraft_version}\"\n    mappings \"net.fabricmc:yarn:${project.yarn_mappings}:v2\"\n    modImplementation \"net.fabricmc:fabric-loader:${project.loader_version}\"\n    modImplementation \"net.fabricmc.fabric-api:fabric-api:${project.fabric_version}\"\n}\nprocessResources {\n    inputs.property \"version\", project.version\n    filesMatching(\"fabric.mod.json\") {\n        expand \"version\": project.version\n    }\n}\njava {\n    sourceCompatibility = JavaVersion.VERSION_21\n    targetCompatibility = JavaVersion.VERSION_21\n}")

write_file("src/main/resources/fabric.mod.json", '{"schemaVersion":1,"id":"orochivisuals","version":"${version}","name":"Orochi Visuals","description":"Custom PvP Visuals","authors":["Orochi"],"environment":"client","entrypoints":{"client":["com.orochi.visuals.OrochiVisuals"]},"mixins":["orochivisuals.mixins.json"],"depends":{"fabricloader":">=0.16.0","minecraft":"~1.21.4","java":">=21","fabric-api":"*"}}')

write_file("src/main/resources/orochivisuals.mixins.json", '{"required":true,"minVersion":"0.8","package":"com.orochi.visuals.mixin","compatibilityLevel":"JAVA_21","client":[],"injectors":{"defaultRequire":1}}')

write_file("src/main/java/com/orochi/visuals/setting/Setting.java", "package com.orochi.visuals.setting;\npublic abstract class Setting {\n    public String name;\n    public Setting(String name) { this.name = name; }\n}")

write_file("src/main/java/com/orochi/visuals/setting/BooleanSetting.java", "package com.orochi.visuals.setting;\npublic class BooleanSetting extends Setting {\n    public boolean enabled;\n    public BooleanSetting(String name, boolean defaultVal) { super(name); this.enabled = defaultVal; }\n    public void toggle() { this.enabled = !this.enabled; }\n}")

write_file("src/main/java/com/orochi/visuals/setting/NumberSetting.java", "package com.orochi.visuals.setting;\npublic class NumberSetting extends Setting {\n    public double value, min, max, increment;\n    public NumberSetting(String name, double defaultVal, double min, double max, double increment) {\n        super(name); this.value = defaultVal; this.min = min; this.max = max; this.increment = increment;\n    }\n    public void setValue(double val) {\n        double precision = 1.0 / increment;\n        this.value = Math.round(Math.max(min, Math.min(max, val)) * precision) / precision;\n    }\n}")

write_file("src/main/java/com/orochi/visuals/module/Module.java", "package com.orochi.visuals.module;\nimport com.orochi.visuals.setting.Setting;\nimport java.util.*;\npublic abstract class Module {\n    public String name, description;\n    public boolean enabled;\n    public List<Setting> settings = new ArrayList<>();\n    public Module(String name, String description, boolean defaultState) {\n        this.name = name; this.description = description; this.enabled = defaultState;\n    }\n    public void addSettings(Setting... settings) { this.settings.addAll(Arrays.asList(settings)); }\n    public void toggle() { this.enabled = !this.enabled; if (this.enabled) onEnable(); else onDisable(); }\n    public void onEnable() {}\n    public void onDisable() {}\n}")

write_file("src/main/java/com/orochi/visuals/module/ModuleManager.java", "package com.orochi.visuals.module;\nimport com.orochi.visuals.module.impl.HudModule;\nimport java.util.*;\npublic class ModuleManager {\n    public List<Module> modules = new ArrayList<>();\n    public ModuleManager() { modules.add(new HudModule()); }\n    @SuppressWarnings(\"unchecked\")\n    public <T extends Module> T getModule(Class<T> clazz) {\n        for (Module m : modules) { if (m.getClass() == clazz) return (T) m; }\n        return null;\n    }\n}")

hud_lines = [
    "package com.orochi.visuals.module.impl;",
    "import com.orochi.visuals.module.Module;",
    "import com.orochi.visuals.setting.BooleanSetting;",
    "import net.minecraft.client.MinecraftClient;",
    "import net.minecraft.client.gui.DrawContext;",
    "public class HudModule extends Module {",
    "    public BooleanSetting watermark = new BooleanSetting(\"Watermark\", true);",
    "    public BooleanSetting coords = new BooleanSetting(\"Coordinates\", true);",
    "    public BooleanSetting fps = new BooleanSetting(\"FPS Counter\", true);",
    "    public HudModule() { super(\"HUD\", \"Interface Orochi Visuals\", true); addSettings(watermark, coords, fps); }",
    "    public void render(DrawContext context) {",
    "        if (!this.enabled) return;",
    "        MinecraftClient mc = MinecraftClient.getInstance();",
    "        if (mc.player == null || mc.getDebugHud().shouldShowDebugHud()) return;",
    "        int accentColor = 0xFF9D4EDD, bgColor = 0xB0121218;",
    "        if (watermark.enabled) {",
    "            String title = \"OROCHI VISUALS\";",
    "            String sub = \" | \" + (fps.enabled ? mc.getCurrentFps() + \" FPS\" : \"1.21.4\");",
    "            int width = mc.textRenderer.getWidth(title + sub) + 12;",
    "            context.fill(8, 8, 8 + width, 24, bgColor);",
    "            context.fill(8, 8, 10, 24, accentColor);",
    "            context.drawTextWithShadow(mc.textRenderer, title, 14, 12, accentColor);",
    "            context.drawTextWithShadow(mc.textRenderer, sub, 14 + mc.textRenderer.getWidth(title), 12, 0xFFE0E0E0);",
    "        }",
    "        if (coords.enabled) {",
    "            int sh = mc.getWindow().getScaledHeight();",
    "            String pos = String.format(\"XYZ: %.0f, %.0f, %.0f\", mc.player.getX(), mc.player.getY(), mc.player.getZ());",
    "            int w = mc.textRenderer.getWidth(pos) + 10;",
    "            context.fill(8, sh - 24, 8 + w, sh - 8, bgColor);",
    "            context.fill(8, sh - 24, 10, sh - 8, accentColor);",
    "            context.drawTextWithShadow(mc.textRenderer, pos, 14, sh - 20, 0xFFFFFFFF);",
    "        }",
    "    }",
    "}"
]
write_file("src/main/java/com/orochi/visuals/module/impl/HudModule.java", "\n".join(hud_lines))

gui_lines = [
    "package com.orochi.visuals.gui;",
    "import com.orochi.visuals.OrochiVisuals;",
    "import com.orochi.visuals.module.Module;",
    "import com.orochi.visuals.setting.*;",
    "import net.minecraft.client.gui.DrawContext;",
    "import net.minecraft.client.gui.screen.Screen;",
    "import net.minecraft.client.gui.widget.TextFieldWidget;",
    "import net.minecraft.text.Text;",
    "public class ClickGuiScreen extends Screen {",
    "    private Module selectedModule;",
    "    private TextFieldWidget searchBox;",
    "    private NumberSetting draggingSlider = null;",
    "    private int guiX, guiY;",
    "    private final int guiWidth = 420, guiHeight = 260;",
    "    public ClickGuiScreen() {",
    "        super(Text.literal(\"Orochi Visuals GUI\"));",
    "        if (!OrochiVisuals.moduleManager.modules.isEmpty()) selectedModule = OrochiVisuals.moduleManager.modules.get(0);",
    "    }",
    "    @Override protected void init() {",
    "        guiX = (this.width - guiWidth) / 2; guiY = (this.height - guiHeight) / 2;",
    "        searchBox = new TextFieldWidget(this.textRenderer, guiX + 12, guiY + 34, 120, 16, Text.literal(\"Search\"));",
    "        searchBox.setPlaceholder(Text.literal(\"Search...\"));",
    "        this.addDrawableChild(searchBox);",
    "    }",
    "    @Override public void render(DrawContext context, int mouseX, int mouseY, float delta) {",
    "        context.fill(0, 0, this.width, this.height, 0x66000000);",
    "        context.fill(guiX, guiY, guiX + guiWidth, guiY + guiHeight, 0xF014141C);",
    "        context.fill(guiX, guiY, guiX + guiWidth, guiY + 26, 0xFF1C1C28);",
    "        context.fill(guiX, guiY + 25, guiX + guiWidth, guiY + 26, 0xFF9D4EDD);",
    "        context.drawTextWithShadow(this.textRenderer, \"OROCHI VISUALS\", guiX + 12, guiY + 9, 0xFF9D4EDD);",
    "        context.drawTextWithShadow(this.textRenderer, \"v1.0 | 1.21.4\", guiX + guiWidth - 75, guiY + 9, 0xFF888899);",
    "        context.fill(guiX + 144, guiY + 26, guiX + 145, guiY + guiHeight, 0xFF2A2A3A);",
    "        String query = searchBox.getText().toLowerCase();",
    "        int modY = guiY + 58;",
    "        for (Module mod : OrochiVisuals.moduleManager.modules) {",
    "            if (!query.isEmpty() && !mod.name.toLowerCase().contains(query)) continue;",
    "            int btnColor = (mod == selectedModule) ? 0xFF282838 : 0xFF1A1A24;",
    "            context.fill(guiX + 12, modY, guiX + 132, modY + 20, btnColor);",
    "            if (mod.enabled) context.fill(guiX + 12, modY, guiX + 15, modY + 20, 0xFF9D4EDD);",
    "            context.drawTextWithShadow(this.textRenderer, mod.name, guiX + 20, modY + 6, mod.enabled ? 0xFFFFFFFF : 0xFF9999AA);",
    "            modY += 24;",
    "        }",
    "        if (selectedModule != null) {",
    "            int setX = guiX + 158, setY = guiY + 36;",
    "            context.drawTextWithShadow(this.textRenderer, selectedModule.name, setX, setY, 0xFFFFFFFF);",
    "            context.drawTextWithShadow(this.textRenderer, selectedModule.description, setX, setY + 12, 0xFF888899);",
    "            setY += 30;",