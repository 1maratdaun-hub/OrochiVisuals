open("settings.gradle", "w", encoding="utf-8").write(
    "pluginManagement {\n"
    "    repositories {\n"
    "        maven { name = 'Fabric'; url = 'https://fabricmc.net' }\n"
    "        mavenCentral()\n"
    "        gradlePluginPortal()\n"
    "    }\n"
    "}\n"
)

open("build.gradle", "w", encoding="utf-8").write(
    "plugins {\n"
    "    id 'fabric-loom' version '1.9.2'\n"
    "}\n"
    "version = project.mod_version\n"
    "group = project.maven_group\n"
    "dependencies {\n"
    "    minecraft \"com.mojang:minecraft:${project.minecraft_version}\"\n"
    "    mappings \"net.fabricmc:yarn:${project.yarn_mappings}:v2\"\n"
    "    modImplementation \"net.fabricmc:fabric-loader:${project.loader_version}\"\n"
    "    modImplementation \"net.fabricmc.fabric-api:fabric-api:${project.fabric_version}\"\n"
    "}\n"
    "processResources {\n"
    "    inputs.property \"version\", project.version\n"
    "    filesMatching(\"fabric.mod.json\") { expand \"version\": project.version }\n"
    "}\n"
    "java {\n"
    "    sourceCompatibility = JavaVersion.VERSION_21\n"
    "    targetCompatibility = JavaVersion.VERSION_21\n"
    "}\n"
)
print("[OK] settings.gradle и build.gradle обновлены!")