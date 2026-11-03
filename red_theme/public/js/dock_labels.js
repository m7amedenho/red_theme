// Show a translated title under each dock icon.
(function () {
    const patch = () => {
        if (!frappe.ui || !frappe.ui.Dock || frappe.ui.Dock.__labels_patched) return;
        frappe.ui.Dock.__labels_patched = true;

        const original = frappe.ui.Dock.prototype.make_dock_item;

        frappe.ui.Dock.prototype.make_dock_item = function (entry) {
            // Translate with the Desk's own translations. This also feeds the
            // tooltip and aria-label, since they read entry.label.
            const translated = entry.label ? { ...entry, label: __(entry.label) } : entry;

            const $item = original.call(this, translated);
            if (!$item) return $item;

            // Add the label only if core didn't already render one.
            if (!$item.find(".dock-item-label").length) {
                $("<span class='dock-item-label'></span>")
                    .text(translated.label)
                    .appendTo($item);
            }
            return $item;
        };

        // Keep the company mark in the dock regardless of the active app.
        const renderLogo = frappe.ui.Dock.prototype.render_logo;
        frappe.ui.Dock.prototype.render_logo = function () {
            renderLogo.call(this);
            this.$header_logo.empty().append(
                $("<img>", {
                    src: "/assets/red_theme/images/Redsvg.svg?v=20261026-3",
                    alt: "Redtch",
                    width: 30,
                    height: 30,
                })
            );
        };

        // Rebuild the dock if it already rendered before this file loaded.
        if (frappe.app && frappe.app.sidebar && frappe.app.sidebar.dock) {
            frappe.app.sidebar.dock.rendered = null;
            frappe.app.sidebar.dock.refresh();
        }
    };

    const fixArabicDatepicker = () => {
        const ar = $.fn.datepicker?.language?.ar;
        if (!ar) return;
        const weekdays = ["الأحد", "الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت"];
        ar.days = [...weekdays];
        ar.daysShort = [...weekdays];
        ar.daysMin = [...weekdays];
        ar.months[9] = "أكتوبر";
        ar.monthsShort[9] = "أكتوبر";
    };

    patch();
    fixArabicDatepicker();
    $(document).on("startup", () => {
        patch();
        fixArabicDatepicker();
    });
})();
