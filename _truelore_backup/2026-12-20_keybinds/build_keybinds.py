import re,os
base={}
order=[]
for l in open('options_snapshot.txt',encoding='utf-8'):
    m=re.match(r'key_([^:]+):([^:\n]+)(?::([^\n]*))?',l.rstrip('\n'))
    if m:
        base[m.group(1)]=(m.group(2),(m.group(3) or '').strip()); order.append(m.group(1))
U='key.keyboard.unknown'
K=lambda k:'key.keyboard.'+k
ov={
# vanilla
'key.saveToolbarActivator':U,'key.loadToolbarActivator':U,
# weapon deep slots (nightmareutils) F/G/H -> H/J/K
'nightmareutils.keybinding.ability.deep_slot_a':K('h'),
'nightmareutils.keybinding.ability.deep_slot_b':K('j'),
'nightmareutils.keybinding.ability.deep_slot_c':K('k'),
'key.tensuramoreskills.ewigkeit_skip':K('backspace'),
'key.tensura_minecolonies.open_roster':K('f7'),
# great sage
'key.greatsage.assess':K('i'),'key.greatsage.scan':K('o'),
'key.greatsage.menu':(K('o'),'CONTROL'),'key.greatsage.magic_sense':(K('i'),'CONTROL'),
'key.greatsage.thought_acceleration':K('semicolon'),
# tr nightmare
'trnightmare.keybinding.dragon_rest':K('apostrophe'),'trnightmare.keybinding.dragon_emote':U,
'trnightmare.keybinding.subordinate_talk':K('left.bracket'),'trnightmare.keybinding.cosmetics':K('right.bracket'),
# epic fight
'key.epicfight.dodge':K('caps.lock'),'key.epicfight.switch_mode':K('y'),
'key.epicfight.skill_gui':(K('p'),'CONTROL'),'key.epicfight.emote':U,
# iron's
'key.irons_spellbooks.spellbook_cast':K('u'),'key.irons_spellbooks.spell_wheel':(K('u'),'CONTROL'),
'key.irons_spellbooks.spell_bar_modifier':U,'key.effortlessbuilding.open_modifiers_screen':U,
# cataclysm: armor shares deep-slot row, weapon ability on backslash
'key.cataclysm.helmet_ability':K('h'),'key.cataclysm.chestplate_ability':K('j'),
'key.cataclysm.boots_ability':K('k'),'key.cataclysm.ability':K('backslash'),
# maps
'key.ftbchunks.map':(K('m'),'CONTROL'),'gui.xaero_new_waypoint':U,'gui.xaero_waypoints_key':U,
'gui.xaero_minimap_settings':U,'gui.xaero_open_settings':U,'gui.xaero_enlarge_map':U,
# storage
'key.sophisticatedbackpacks.open_backpack':(K('b'),'CONTROL'),
'key.sophisticatedbackpacks.inventory_interaction':U,
'key.sophisticatedbackpacks.toggle_upgrade_1':U,'key.sophisticatedbackpacks.toggle_upgrade_2':U,
'key.toms_storage.open_terminal':U,'key.curios.open.desc':U,
# voice chat
'key.voice_chat':K('f9'),'key.mute_microphone':K('f10'),'key.disable_voice_chat':U,
'key.voice_chat_group':U,'key.hide_icons':U,
# misc conflicts / rare
'key.deeperdarker.boost':K('left.control'),'key.deeperdarker.transmit':U,
'supplementaries.keybind.quiver':U,
'key.twilightforest.swap_hotbar':U,'key.twilightforest.zoom':U,'key.twilightforest.item_display_map_cycle':U,
'key.block_factorys_bosses.dodge_roll':U,
'quark.keybind.lock_rotation':U,'quark.keybind.change_hotbar':U,'quark.keybind.variant_selector':U,'quark.keybind.camera_mode':U,
'iris.keybind.toggleShaders':U,'iris.keybind.reload':U,'iris.keybind.shaderPackSelection':U,
'key.kubejs.kubedex':U,
'key.effortlessbuilding.open_radial_menu':K('right.alt'),
'key.effortlessbuilding.undo.desc':U,'key.effortlessbuilding.redo.desc':U,
'key.relics.active_abilities_list':'key.mouse.4',
'placebo.toggleWings':U,'placebo.toggleTrails':U,'key.hearthandharvest.poop':U,
'key.the_bumblezone.beehemoth_down':K('left.control'),
# parcool: só crawl/hang/climb ativos
'key.parcool.crawl':'key.mouse.5','key.parcool.fast_move':U,'key.parcool.slide_down':U,
'key.parcool.dodge':U,'key.parcool.breakfall':U,'key.parcool.horizontal_wall_run':U,
'key.parcool.hide_in_block':U,'key.parcool.enable':U,'key.parcool.open_setting_skilltree':U,
}
missing=[k for k in ov if k not in base]
print('missing:',missing)
out={}
for k in order:
    v=ov.get(k,base[k])
    if isinstance(v,str): v=(v,'')
    out[k]=v
with open('keybindings.txt','w',encoding='utf-8',newline='\n') as f:
    for k in order:
        key,mod=out[k]
        f.write(f'key_{k}:{key}'+(f':{mod}' if mod and mod!='NONE' else '')+'\n')
# conflict check (in-game keys only; ignore GUI-only mods)
gui=('key.jei.','key.ftbquests.gui','key.structurize.','key.trashslot.','key.sophisticatedcore.','key.ponder','key.jade.','key.relics.research','gui.xaero_quick','key.epicfight.lock_on_shift','key.epicfight.show_tooltip','create.keyinfo','ftbultimine.change','quark.keybind.back','key.ftbchunks.minimap')
from collections import defaultdict
d=defaultdict(list)
for k,(key,mod) in out.items():
    if key==U or k.startswith(gui): continue
    d[(key,mod)].append(k)
for kk,v in sorted(d.items()):
    if len(v)>1: print(kk,v)
print(len(out),'entries,',sum(1 for k in ov),'overrides')
